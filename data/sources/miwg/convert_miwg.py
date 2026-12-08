#!/usr/bin/env python3
"""Convert a BPMN 2.0.2 XML file (OMG BPMN MIWG reference model) into an answer key (key.json), faithfully.

Usage:
    python3 -I data/sources/miwg/convert_miwg.py <reference.bpmn> <out/key.json>

Every node and edge type is the BPMN 2.0.2 XML element name (Semantic.xsd), nothing renamed:
  participant, lane, task, userTask, ..., startEvent, intermediateCatchEvent, boundaryEvent, ...,
  exclusiveGateway, ..., dataObjectReference, dataStoreReference, textAnnotation, group
  sequenceFlow, messageFlow, association, dataInputAssociation, dataOutputAssociation
Extra fields, copied from the file:
  event_definitions  the eventDefinition child elements of an event, e.g. ["messageEventDefinition"]
  attached_to        a boundaryEvent's attachedToRef
  bounds             [x, y, width, height] of the shape in the file's BPMN DI (the real diagram)
  waypoints          [[x, y], ...] of the edge in the file's BPMN DI
  parent             containment as drawn: lane -> participant (or enclosing lane); flow node -> innermost
                     lane, else its participant; node inside a subProcess -> that subProcess
Labels are the element's name attribute (a textAnnotation's text). A data reference without a name
takes the name of the dataObject/dataStore it references (that is what modelling tools display).
Nothing is skipped, renamed or re-oriented. Ids are the BPMN element ids.
"""
import json
import sys
from pathlib import Path

from lxml import etree

NS = "http://www.omg.org/spec/BPMN/20100524/MODEL"
DI = "http://www.omg.org/spec/BPMN/20100524/DI"
DC = "http://www.omg.org/spec/DD/20100524/DC"
DIW = "http://www.omg.org/spec/DD/20100524/DI"
DIAGRAM_TYPE = "bpmn"

FLOW_NODES = {"task", "userTask", "serviceTask", "sendTask", "receiveTask", "manualTask", "scriptTask",
              "businessRuleTask", "callActivity", "subProcess", "transaction", "adHocSubProcess",
              "startEvent", "endEvent", "intermediateCatchEvent", "intermediateThrowEvent", "boundaryEvent",
              "exclusiveGateway", "parallelGateway", "inclusiveGateway", "eventBasedGateway", "complexGateway",
              "dataObjectReference", "dataStoreReference", "textAnnotation", "group"}
SUBPROCESS = {"subProcess", "transaction", "adHocSubProcess"}


def q(tag, ns=NS):
    return f"{{{ns}}}{tag}"


def local(el):
    return etree.QName(el).localname


def clean(s):
    return " ".join((s or "").split())


def convert(path):
    root = etree.parse(str(path)).getroot()
    by_id = {el.get("id"): el for el in root.iter() if isinstance(el.tag, str) and el.get("id")}

    # real diagram geometry (BPMN DI)
    bounds, waypoints = {}, {}
    for sh in root.iter(q("BPMNShape", DI)):
        b = sh.find(q("Bounds", DC))
        if b is not None and sh.get("bpmnElement"):
            bounds[sh.get("bpmnElement")] = [float(b.get(k)) for k in ("x", "y", "width", "height")]
    for ed in root.iter(q("BPMNEdge", DI)):
        if ed.get("bpmnElement"):
            waypoints[ed.get("bpmnElement")] = [[float(w.get("x")), float(w.get("y"))]
                                                for w in ed.findall(q("waypoint", DIW))]

    participants = {p.get("id"): p for p in root.iter(q("participant"))}
    pool_of_process = {p.get("processRef"): pid for pid, p in participants.items() if p.get("processRef")}

    nodes, parent = {}, {}
    for pid, p in participants.items():
        nodes[pid] = {"id": pid, "type": "participant", "label": clean(p.get("name"))}
        parent[pid] = None

    lane_of = {}
    for proc in root.iter(q("process")):
        pool = pool_of_process.get(proc.get("id"))

        def walk(lane, enclosing):
            lid = lane.get("id")
            nodes[lid] = {"id": lid, "type": "lane", "label": clean(lane.get("name"))}
            parent[lid] = enclosing or pool
            for ref in lane.findall(q("flowNodeRef")):
                lane_of[(ref.text or "").strip()] = lid
            for cls in lane.findall(q("childLaneSet")):
                for child in cls.findall(q("lane")):
                    walk(child, lid)

        for ls in proc.findall(q("laneSet")):
            for lane in ls.findall(q("lane")):
                walk(lane, None)

    owner_proc = {}
    for el in root.iter():
        if not isinstance(el.tag, str) or etree.QName(el).namespace != NS or local(el) not in FLOW_NODES:
            continue
        fid, tag = el.get("id"), local(el)
        if tag == "textAnnotation":
            t = el.find(q("text"))
            label = clean(t.text if t is not None else "")
        elif tag == "group":
            cv = by_id.get(el.get("categoryValueRef"))
            label = clean(cv.get("value") if cv is not None else "")
        else:
            label = clean(el.get("name"))
            ref = el.get("dataObjectRef") or el.get("dataStoreRef")
            if not label and ref in by_id:
                label = clean(by_id[ref].get("name"))
        n = {"id": fid, "type": tag, "label": label}
        defs = [local(c) for c in el if isinstance(c.tag, str) and local(c).endswith("EventDefinition")]
        if tag.endswith("Event"):
            n["event_definitions"] = defs
        if tag == "boundaryEvent":
            n["attached_to"] = el.get("attachedToRef")
        nodes[fid] = n
        # containment: enclosing subProcess, else lane, else participant of the process
        anc, sub, proc = el.getparent(), None, None
        while anc is not None:
            if isinstance(anc.tag, str) and local(anc) in SUBPROCESS and sub is None:
                sub = anc.get("id")
            if isinstance(anc.tag, str) and local(anc) == "process":
                proc = anc.get("id")
                break
            anc = anc.getparent()
        owner_proc[fid] = proc
        parent[fid] = sub or lane_of.get(fid) or pool_of_process.get(proc)

    edges = []

    def add(eid, etype, s, t, label=""):
        e = {"id": eid, "type": etype, "source": s, "target": t, "label": label}
        if eid in waypoints:
            e["waypoints"] = waypoints[eid]
        edges.append(e)

    for sf in root.iter(q("sequenceFlow")):
        add(sf.get("id"), "sequenceFlow", sf.get("sourceRef"), sf.get("targetRef"), clean(sf.get("name")))
    for mf in root.iter(q("messageFlow")):
        add(mf.get("id"), "messageFlow", mf.get("sourceRef"), mf.get("targetRef"), clean(mf.get("name")))
    for a in root.iter(q("association")):
        add(a.get("id"), "association", a.get("sourceRef"), a.get("targetRef"))

    def data_ref(ref):
        """sourceRef/targetRef of a data association may name the dataObject; use its reference node."""
        if ref in nodes:
            return ref
        for nid, n in nodes.items():
            el = by_id.get(nid)
            if el is not None and (el.get("dataObjectRef") == ref or el.get("dataStoreRef") == ref):
                return nid
        return ref

    for kind in ("dataInputAssociation", "dataOutputAssociation"):
        for da in root.iter(q(kind)):
            act = da.getparent().get("id")  # owned by the activity/event
            srcs = [data_ref((s.text or "").strip()) for s in da.findall(q("sourceRef"))]
            tgt = da.find(q("targetRef"))
            tgt = data_ref((tgt.text or "").strip()) if tgt is not None else None
            if kind == "dataInputAssociation":
                for s in srcs:
                    add(da.get("id"), kind, s, act)
            elif tgt:
                add(da.get("id"), kind, act, tgt)

    out_nodes = []
    for nid, n in nodes.items():
        n["parent"] = parent.get(nid) if parent.get(nid) in nodes else None
        if nid in bounds:
            n["bounds"] = bounds[nid]
        out_nodes.append(n)
    ids = {n["id"] for n in out_nodes}
    dangling = [e["id"] for e in edges if e["source"] not in ids or e["target"] not in ids]
    return {"diagram_type": DIAGRAM_TYPE, "nodes": out_nodes, "edges": edges}, dangling


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 2
    key, dangling = convert(argv[1])
    Path(argv[2]).parent.mkdir(parents=True, exist_ok=True)
    Path(argv[2]).write_text(json.dumps(key, indent=2, ensure_ascii=False) + "\n")
    print(f"{argv[2]}: {len(key['nodes'])} nodes, {len(key['edges'])} edges"
          + (f", dangling edges {dangling}" if dangling else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
