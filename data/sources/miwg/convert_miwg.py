#!/usr/bin/env python3
"""Convert a BPMN 2.0 XML file (OMG BPMN MIWG reference model) into a benchmark answer key (key.json).

Usage:
    python3 -I data/sources/miwg/convert_miwg.py <reference.bpmn> <out/key.json>

Mapping (see data/sources/miwg/README.md for details):
  participant                 -> pool (label = participant name)
  lane (laneSet, nested ok)   -> lane (parent = pool; nested lane -> enclosing lane)
  flow nodes                  -> vocab type; events refined by eventDefinition
  boundaryEvent               -> boundaryEvent (parent = attachedToRef)
  nodes inside a subProcess   -> parent = that subProcess
  other flow nodes            -> parent = innermost lane, else pool of their process
  dataObjectReference         -> dataObject ; dataStoreReference -> dataStore
  sequenceFlow / messageFlow  -> sequenceFlow / messageFlow (label = name)
  association, dataInput/OutputAssociation -> association, always oriented data -> activity
Node ids and edge ids are the BPMN element ids. Unnamed tasks, lanes, pools and data nodes are
skipped (with their edges); unnamed events and gateways are kept with an empty label.
Duplicate type+label pairs get a " (2)", " (3)" ... suffix.
"""
import json
import sys
from pathlib import Path

from lxml import etree

NS = "http://www.omg.org/spec/BPMN/20100524/MODEL"
DIAGRAM_TYPE = "bpmn_advanced"

TASK_TYPES = {
    "task": "task", "userTask": "userTask", "serviceTask": "serviceTask", "sendTask": "sendTask",
    "receiveTask": "receiveTask", "manualTask": "manualTask", "scriptTask": "scriptTask",
    "businessRuleTask": "businessRuleTask", "callActivity": "callActivity",
    "subProcess": "subProcess", "transaction": "subProcess", "adHocSubProcess": "subProcess",
}
SUBPROCESS_TAGS = {"subProcess", "transaction", "adHocSubProcess"}
GATEWAYS = {
    "exclusiveGateway": "exclusiveGateway", "parallelGateway": "parallelGateway",
    "inclusiveGateway": "inclusiveGateway", "eventBasedGateway": "eventBasedGateway",
}
EVENT_TAGS = {"startEvent", "endEvent", "intermediateCatchEvent", "intermediateThrowEvent", "boundaryEvent"}
ACTIVITY_TYPES = set(TASK_TYPES.values())
DATA_TYPES = {"dataObject", "dataStore"}
EVENT_TYPES = {"startEvent", "messageStartEvent", "timerStartEvent", "endEvent", "messageEndEvent",
               "errorEndEvent", "terminateEndEvent", "intermediateEvent", "messageIntermediateEvent",
               "timerIntermediateEvent", "boundaryEvent"}
EVENT_GATEWAY_TYPES = EVENT_TYPES | set(GATEWAYS.values())
ASSOC_TARGET_TYPES = ACTIVITY_TYPES | EVENT_TYPES


def q(tag):
    return "{%s}%s" % (NS, tag)


def local(el):
    return etree.QName(el).localname


def clean(s):
    return " ".join((s or "").split())


def event_type(el):
    """Vocab type of an event element, refined by its (first recognised) event definition."""
    tag = local(el)
    defs = {local(c) for c in el if isinstance(c.tag, str) and local(c).endswith("EventDefinition")}
    if tag == "boundaryEvent":
        return "boundaryEvent"
    if tag == "startEvent":
        if "messageEventDefinition" in defs:
            return "messageStartEvent"
        if "timerEventDefinition" in defs:
            return "timerStartEvent"
        return "startEvent"
    if tag == "endEvent":
        if "messageEventDefinition" in defs:
            return "messageEndEvent"
        if "errorEventDefinition" in defs:
            return "errorEndEvent"
        if "terminateEventDefinition" in defs:
            return "terminateEndEvent"
        return "endEvent"
    # intermediateCatchEvent / intermediateThrowEvent
    if "messageEventDefinition" in defs:
        return "messageIntermediateEvent"
    if "timerEventDefinition" in defs:
        return "timerIntermediateEvent"
    return "intermediateEvent"


def convert(path):
    root = etree.parse(str(path)).getroot()
    warnings = []

    # Element lookup by id, for resolving references.
    by_id = {el.get("id"): el for el in root.iter() if isinstance(el.tag, str) and el.get("id")}

    # Pools: participant id -> (name, processRef)
    participants = {}
    for p in root.iter(q("participant")):
        participants[p.get("id")] = (clean(p.get("name")), p.get("processRef"))
    pool_of_process = {}
    for pid, (_, proc) in participants.items():
        if proc:
            pool_of_process[proc] = pid

    # Lanes: lane id -> (name, pool id, enclosing lane id); node id -> innermost lane id
    lane_info, lane_of_node = {}, {}
    for proc in root.iter(q("process")):
        pool = pool_of_process.get(proc.get("id"))

        def walk(lane, enclosing):
            lid = lane.get("id")
            lane_info[lid] = (clean(lane.get("name")), pool, enclosing)
            for ref in lane.findall(q("flowNodeRef")):
                lane_of_node[(ref.text or "").strip()] = lid
            for cls in lane.findall(q("childLaneSet")):
                for child in cls.findall(q("lane")):
                    walk(child, lid)

        for ls in proc.iter(q("laneSet")):
            for lane in ls.findall(q("lane")):
                walk(lane, None)

    # Flow elements per process, with their enclosing subprocess (if any).
    flow_el = {}      # id -> element
    container = {}    # id -> enclosing subProcess id or None
    process_of = {}   # id -> process id
    for proc in root.iter(q("process")):
        for el in proc.iter():
            if not isinstance(el.tag, str):
                continue
            tag = local(el)
            if el.tag.split("}")[0][1:] != NS:
                continue
            if tag in TASK_TYPES or tag in GATEWAYS or tag in EVENT_TAGS or tag in (
                    "dataObjectReference", "dataStoreReference", "complexGateway"):
                fid = el.get("id")
                flow_el[fid] = el
                process_of[fid] = proc.get("id")
                anc = el.getparent()
                container[fid] = None
                while anc is not None and anc is not proc:
                    if isinstance(anc.tag, str) and local(anc) in SUBPROCESS_TAGS:
                        container[fid] = anc.get("id")
                        break
                    anc = anc.getparent()

    # dataObject id -> dataObjectReference id(s)
    ref_of_dataobj = {}
    for fid, el in flow_el.items():
        if local(el) == "dataObjectReference" and el.get("dataObjectRef"):
            ref_of_dataobj.setdefault(el.get("dataObjectRef"), fid)

    # Build candidate nodes (before skipping).
    nodes = {}  # id -> dict(type, label, parent_chain)
    for pid, (name, _) in participants.items():
        nodes[pid] = {"type": "pool", "label": name, "chain": []}
    for lid, (name, pool, enclosing) in lane_info.items():
        chain = [enclosing] if enclosing else []
        chain.append(pool)
        nodes[lid] = {"type": "lane", "label": name, "chain": chain}
    for fid, el in flow_el.items():
        tag = local(el)
        name = clean(el.get("name"))
        if tag in TASK_TYPES:
            ntype = TASK_TYPES[tag]
        elif tag in GATEWAYS:
            ntype = GATEWAYS[tag]
        elif tag in EVENT_TAGS:
            ntype = event_type(el)
        elif tag == "dataObjectReference":
            ntype = "dataObject"
            if not name and el.get("dataObjectRef") in by_id:
                name = clean(by_id[el.get("dataObjectRef")].get("name"))
        elif tag == "dataStoreReference":
            ntype = "dataStore"
            if not name and el.get("dataStoreRef") in by_id:
                name = clean(by_id[el.get("dataStoreRef")].get("name"))
        else:
            warnings.append(f"unsupported element {tag} {fid} ignored")
            continue
        chain = []
        if container.get(fid):
            chain.append(container[fid])
        if tag == "boundaryEvent" and el.get("attachedToRef"):
            chain.append(el.get("attachedToRef"))
        if fid in lane_of_node:
            chain.append(lane_of_node[fid])
        pool = pool_of_process.get(process_of[fid])
        if pool:
            chain.append(pool)
        nodes[fid] = {"type": ntype, "label": name, "chain": chain}

    kept = {}
    for nid, n in nodes.items():
        if n["label"] or n["type"] in EVENT_GATEWAY_TYPES:
            kept[nid] = n
        else:
            warnings.append(f"skipped unnamed {n['type']} {nid}")

    # Parent = nearest kept element of the chain (lane/pool/subprocess/attached activity).
    def parent_of(nid):
        for cand in nodes[nid]["chain"]:
            if cand in kept and cand != nid:
                return cand
        return None

    # Deduplicate type+label.
    counts = {}
    for nid, n in kept.items():
        if not n["label"]:
            continue
        key = (n["type"], n["label"])
        counts[key] = counts.get(key, 0) + 1
        if counts[key] > 1:
            n["label"] = f"{n['label']} ({counts[key]})"
            warnings.append(f"renamed duplicate {n['type']} {nid} -> '{n['label']}'")

    out_nodes = []
    for nid, n in kept.items():
        out_nodes.append({"id": nid, "type": n["type"], "label": n["label"], "label_id": None,
                          "parent": parent_of(nid)})

    # Edges
    edges, seen = [], set()

    def add_edge(eid, etype, src, tgt, label=""):
        if src not in kept or tgt not in kept:
            return
        sig = (etype, src, tgt, label)
        if sig in seen:
            return
        seen.add(sig)
        edges.append({"id": eid, "type": etype, "source": src, "target": tgt,
                      "label": label, "label_id": None, "order": None})

    for proc in root.iter(q("process")):
        for sf in proc.iter(q("sequenceFlow")):
            add_edge(sf.get("id"), "sequenceFlow", sf.get("sourceRef"), sf.get("targetRef"),
                     clean(sf.get("name")))
    for mf in root.iter(q("messageFlow")):
        add_edge(mf.get("id"), "messageFlow", mf.get("sourceRef"), mf.get("targetRef"),
                 clean(mf.get("name")))

    def data_node(ref):
        """Map a referenced id to a kept data node id, or None."""
        if ref in kept and kept[ref]["type"] in DATA_TYPES:
            return ref
        if ref in ref_of_dataobj and ref_of_dataobj[ref] in kept:
            return ref_of_dataobj[ref]
        return None

    def orient(eid, a, b, label=""):
        """Association: data node is the source, activity the target."""
        da, db = data_node(a), data_node(b)
        if da and not db and kept.get(b, {}).get("type") in ASSOC_TARGET_TYPES:
            add_edge(eid, "association", da, b, label)
        elif db and not da and kept.get(a, {}).get("type") in ASSOC_TARGET_TYPES:
            add_edge(eid, "association", db, a, label)

    n_assoc = 0
    for proc in root.iter(q("process")):
        for assoc in proc.iter(q("association")):
            n_assoc += 1
            orient(assoc.get("id") or f"assoc_{n_assoc}", assoc.get("sourceRef"), assoc.get("targetRef"),
                   clean(assoc.get("name")))
    for act in root.iter():
        if not isinstance(act.tag, str) or act.get("id") not in kept:
            continue
        for din in act.findall(q("dataInputAssociation")):
            n_assoc += 1
            src = (din.findtext(q("sourceRef")) or "").strip()
            orient(din.get("id") or f"dia_{n_assoc}", src, act.get("id"))
        for dout in act.findall(q("dataOutputAssociation")):
            n_assoc += 1
            tgt = (dout.findtext(q("targetRef")) or "").strip()
            orient(dout.get("id") or f"doa_{n_assoc}", tgt, act.get("id"))

    return {"diagram_type": DIAGRAM_TYPE, "nodes": out_nodes, "edges": edges}, warnings


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    key, warnings = convert(Path(argv[0]))
    Path(argv[1]).parent.mkdir(parents=True, exist_ok=True)
    Path(argv[1]).write_text(json.dumps(key, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for w in warnings:
        print("warn:", w, file=sys.stderr)
    print(f"{len(key['nodes'])} nodes, {len(key['edges'])} edges -> {argv[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
