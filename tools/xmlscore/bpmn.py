"""BPMN 2.0 XML (OMG BPMN 2.0.2: Semantic.xsd + BPMNDI.xsd) read as written, and rules quoted from the BPMN spec.

Reading. Ids, tag names and attribute names are the file's own; nothing is renamed.
- Nodes are the elements drawn in the file's BPMN DI (a BPMNShape points at them with @bpmnElement).
  A file without BPMN DI uses its flow nodes, participants, lanes, data object/store references and artifacts.
- Node type = the tag name. Events add the tag names of their event definitions, and the attributes
  cancelActivity="false" (boundaryEvent) and isInterrupting="false" (startEvent): each changes the symbol.
  Example: "boundaryEvent|timerEventDefinition|cancelActivity=false".
- Label = @name. textAnnotation: its <text>. group: "<Category name>.<CategoryValue value>" (spec p.68: "The name
  of the Category and the value of the CategoryValue separated by delineator "." provides the label for the Group.")
- Bounds = the BPMNShape's dc:Bounds (x, y, width, height).
- Edges are the connecting elements drawn in the BPMN DI (a BPMNEdge points at them); without DI, all of them.
  sequenceFlow, messageFlow, association, conversationLink: @sourceRef -> @targetRef.
  dataInputAssociation: each <sourceRef> -> the element it is written in; dataOutputAssociation: the element it is
  written in -> <targetRef>. (Spec p.223: "The DataInputAssociation can be used to associate an ItemAwareElement
  element with a DataInput contained in an Activity"; the association is written inside that Activity, and the
  Activity's own DataInput/DataOutput is not drawn.)
  A reference to a dataObject/dataStore drawn through exactly one dataObjectReference/dataStoreReference is read
  as that reference, which is the drawn element.
- Nesting: innermost lane -> the flow nodes in its flowNodeRef; lane -> child lane; participant -> its top lanes or,
  without lanes, the elements of its process; subProcess/transaction/adHocSubProcess -> what is written inside it;
  the activity in @attachedToRef -> the boundaryEvent.
"""
from collections import defaultdict

from .common import Graph, check, clean, elements, local, ns, parse

MODEL = "http://www.omg.org/spec/BPMN/20100524/MODEL"
DI = "http://www.omg.org/spec/BPMN/20100524/DI"
DC = "http://www.omg.org/spec/DD/20100524/DC"

ACTIVITIES = {"task", "userTask", "serviceTask", "sendTask", "receiveTask", "manualTask", "scriptTask",
              "businessRuleTask", "callActivity", "subProcess", "transaction", "adHocSubProcess"}
EVENTS = {"startEvent", "endEvent", "intermediateCatchEvent", "intermediateThrowEvent", "boundaryEvent",
          "implicitThrowEvent"}
GATEWAYS = {"exclusiveGateway", "parallelGateway", "inclusiveGateway", "eventBasedGateway", "complexGateway"}
CHOREOGRAPHY = {"choreographyTask", "subChoreography", "callChoreography"}
CONVERSATIONS = {"conversation", "subConversation", "callConversation"}
FLOW_NODES = ACTIVITIES | EVENTS | GATEWAYS | CHOREOGRAPHY
NODES_WITHOUT_DI = FLOW_NODES | CONVERSATIONS | {"participant", "lane", "dataObjectReference", "dataStoreReference",
                                                  "textAnnotation", "group"}
EDGES = {"sequenceFlow", "messageFlow", "association", "dataInputAssociation", "dataOutputAssociation",
         "conversationLink"}
CONTAINERS = {"subProcess", "transaction", "adHocSubProcess"}


def q(tag, namespace=MODEL):
    return f"{{{namespace}}}{tag}"


def ref(value):
    """BPMN references are xsd:QName ("tns:id" or "id"); ids themselves never contain ':'."""
    value = (value or "").strip()
    return value.split(":")[-1] if value else None


_KIND = None


def kind(tag):
    """For flow nodes, the official supertype directly below tFlowNode in Semantic.xsd (tActivity, tEvent, tGateway,
    tChoreographyActivity); for anything else the tag itself. Used only when pairing by kind (match.compare)."""
    global _KIND
    if _KIND is None:
        from lxml import etree
        from .common import XSD
        xs = "{http://www.w3.org/2001/XMLSchema}"
        r = etree.parse(str(XSD / "bpmn" / "Semantic.xsd")).getroot()
        el_type = {e.get("name"): e.get("type") for e in r.findall(xs + "element") if e.get("type")}
        parent = {}
        for ct in r.findall(xs + "complexType"):
            ext = ct.find(f"{xs}complexContent/{xs}extension")
            if ext is not None:
                parent[ct.get("name")] = ext.get("base")
        _KIND = {}
        for name, t in el_type.items():
            chain = []
            while t:
                chain.append(t)
                t = parent.get(t)
            _KIND[name] = chain[chain.index("tFlowNode") - 1] if "tFlowNode" in chain[1:] else name
    return _KIND.get(tag, tag)


def type_key(el, by_id):
    tag = local(el)
    parts = [tag]
    if tag in EVENTS:
        defs = [local(c) for c in el if isinstance(c.tag, str) and ns(c) == MODEL and local(c).endswith("EventDefinition")]
        for r in el.findall(q("eventDefinitionRef")):
            d = by_id.get(ref(r.text))
            if d is not None:
                defs.append(local(d))
        parts += sorted(defs)
        if tag == "boundaryEvent" and el.get("cancelActivity") == "false":
            parts.append("cancelActivity=false")
        if tag == "startEvent" and el.get("isInterrupting") == "false":
            parts.append("isInterrupting=false")
    return "|".join(parts)


def label(el, by_id):
    tag = local(el)
    if tag == "textAnnotation":
        t = el.find(q("text"))
        return clean(t.text if t is not None else "")
    if tag == "group":
        cv = by_id.get(ref(el.get("categoryValueRef")))
        if cv is None:
            return ""
        cat = cv.getparent()
        name = clean(cat.get("name")) if cat is not None and local(cat) == "category" else ""
        value = clean(cv.get("value"))
        return f"{name}.{value}" if name else value
    return clean(el.get("name"))


def _enclosing(el, kinds):
    anc = el.getparent()
    while anc is not None:
        if isinstance(anc.tag, str) and ns(anc) == MODEL and local(anc) in kinds:
            return anc
        anc = anc.getparent()
    return None


def read(path):
    root = parse(path).getroot()
    g = Graph("bpmn")
    by_id = {e.get("id"): e for e in elements(root) if ns(e) == MODEL and e.get("id")}
    shapes = {}
    for sh in root.iter(q("BPMNShape", DI)):
        eid = ref(sh.get("bpmnElement"))
        if not eid or eid in shapes:
            continue
        b = sh.find(q("Bounds", DC))
        try:
            shapes[eid] = [float(b.get(k)) for k in ("x", "y", "width", "height")] if b is not None else None
        except (TypeError, ValueError):
            shapes[eid] = None
            g.notes.append(f"BPMNShape for {eid}: bounds are not numbers")
    has_di = bool(shapes)
    for sid in shapes:
        if sid not in by_id:
            g.notes.append(f"BPMNShape points at {sid}, which is not in the file")

    for nid, el in by_id.items():
        tag = local(el)
        if tag in EDGES:
            continue
        if (has_di and nid in shapes) or (not has_di and tag in NODES_WITHOUT_DI):
            g.nodes[nid] = {"type": type_key(el, by_id), "kind": kind(tag), "label": label(el, by_id),
                            "bounds": shapes.get(nid)}

    def resolve(r):
        if r is None or r in g.nodes:
            return r
        el = by_id.get(r)
        if el is not None and local(el) in ("dataObject", "dataStore"):
            attr = "dataObjectRef" if local(el) == "dataObject" else "dataStoreRef"
            hits = [nid for nid in g.nodes if ref(by_id[nid].get(attr)) == r]
            if len(hits) == 1:
                return hits[0]
        return r

    drawn_edges = {ref(e.get("bpmnElement")) for e in root.iter(q("BPMNEdge", DI))}
    for el in elements(root):
        if ns(el) != MODEL or local(el) not in EDGES:
            continue
        if has_di and el.get("id") not in drawn_edges:
            continue  # in the model but not in the picture (like undrawn elements)
        tag, eid = local(el), el.get("id") or f"{local(el)}@{el.sourceline}"
        if tag == "dataInputAssociation":
            owner = el.getparent().get("id")
            pairs = [(resolve(ref(s.text)), owner) for s in el.findall(q("sourceRef"))]
        elif tag == "dataOutputAssociation":
            owner = el.getparent().get("id")
            t = el.find(q("targetRef"))
            pairs = [(owner, resolve(ref(t.text)) if t is not None else None)]
        else:
            pairs = [(resolve(ref(el.get("sourceRef"))), resolve(ref(el.get("targetRef"))))]
        if not pairs:
            g.notes.append(f"{tag} {eid} has no sourceRef")
        for k, (s, t) in enumerate(pairs):
            g.edges.append({"id": eid if len(pairs) == 1 else f"{eid}#{k}", "type": tag, "source": s, "target": t,
                            "label": clean(el.get("name"))})
            for end in (s, t):
                if end not in g.nodes:
                    g.notes.append(f"{tag} {eid}: end {end} is not a {'drawn ' if has_di else ''}element")

    # containment
    pool_of_process = {ref(p.get("processRef")): p.get("id") for p in root.iter(q("participant")) if p.get("processRef")}
    lane_of, lane_parent, lane_holder = {}, {}, {}

    def walk(lane, parent, holder):
        lid = lane.get("id")
        lane_parent[lid], lane_holder[lid] = parent, holder
        for r in lane.findall(q("flowNodeRef")):
            lane_of[ref(r.text)] = lid  # child lanes are walked later, so the innermost lane wins
        for cls in lane.findall(q("childLaneSet")):
            for c in cls.findall(q("lane")):
                walk(c, lid, holder)

    for ls in root.iter(q("laneSet")):
        h = ls.getparent()
        top = pool_of_process.get(h.get("id")) if local(h) == "process" else h.get("id")
        for lane in ls.findall(q("lane")):
            walk(lane, top, h.get("id"))

    container, process, participant = {}, {}, {}
    for nid, el in by_id.items():
        c = _enclosing(el, CONTAINERS | {"process"})
        container[nid] = c.get("id") if c is not None else None
        p = _enclosing(el, {"process"})
        process[nid] = p.get("id") if p is not None else None
        participant[nid] = nid if local(el) == "participant" else pool_of_process.get(process[nid])

    for nid, el in by_id.items():
        if nid not in g.nodes:
            continue
        tag = local(el)
        if tag == "participant":
            continue
        if tag == "lane":
            parent = lane_parent.get(nid)
        elif tag == "boundaryEvent":
            parent = ref(el.get("attachedToRef"))
        else:
            c = _enclosing(el, CONTAINERS | {"process"})
            lane = lane_of.get(nid)
            if lane and c is not None and lane_holder.get(lane) == c.get("id"):
                parent = lane
            elif c is not None and local(c) in CONTAINERS:
                parent = c.get("id")
            elif c is not None:
                parent = pool_of_process.get(c.get("id"))
            else:
                parent = None
        if parent in g.nodes:
            g.nesting.add((parent, nid))

    g.extra.update(by_id=by_id, has_di=has_di, container=container, process=process, participant=participant)
    return g


SPEC = "OMG BPMN 2.0.2 (formal/2013-12-09)"
RULES = {
    "start_no_incoming": ("p.244", "A Start Event MUST NOT be a target for Sequence Flows; it MUST NOT have incoming "
                                   "Sequence Flows."),
    "start_has_outgoing": ("p.244", "A Start Event MUST be a source for a Sequence Flow."),
    "end_no_outgoing": ("p.248", "An End Event MUST NOT be a source for Sequence Flows; that is, there MUST NOT be "
                                 "outgoing Sequence Flows."),
    "boundary_no_incoming": ("p.258", "If the Intermediate Event is attached to the boundary of an Activity: The "
                                      "Intermediate Event MUST NOT be a target for a Sequence Flow; it cannot have an "
                                      "incoming Sequence Flows."),
    "boundary_has_outgoing": ("p.258", "The Intermediate Event MUST be a source for a Sequence Flow. [...] An exception "
                                       "to this: an Intermediate Event with a Compensation trigger MUST NOT have an "
                                       "outgoing Sequence Flow (it MAY have an outgoing Association)."),
    "sequence_flow_ends": ("p.97, Table 8.51", "sourceRef: [...] For a Process: Of the types of FlowNode, only "
                                               "Activities, Gateways, and Events can be the source. [...] targetRef: [...] "
                                               "only Activities, Gateways, and Events can be the target."),
    "sequence_flow_one_pool": ("p.111", "The Sequence Flows can cross the boundaries between Lanes of a Pool [...], "
                                        "but cannot cross the boundaries of a Pool."),
    "sequence_flow_subprocess_boundary": ("p.30", "Note that Sequence Flows cannot cross the boundary of a Sub-Process."),
    "message_flow_ends": ("p.122", "Of the types of InteractionNode, only Pools/Participants, Activities, and Events "
                                   "can be the source of a Message Flow. [...] only Pools/Participants, Activities, "
                                   "and Events can be the target of a Message Flow."),
    "message_flow_separate_pools": ("p.119", "A Message Flow MUST connect two separate Pools. [...] They MUST NOT "
                                             "connect two objects within the same Pool."),
    "gateway_merge_or_split": ("p.289", "A Gateway MUST have either multiple incoming Sequence Flows or multiple "
                                        "outgoing Sequence Flows (i.e., it MUST merge or split the flow)."),
}


def _c(rule, element, ok, detail=""):
    page, text = RULES[rule]
    return check(rule, f"{SPEC} {page}: \"{text}\"", element, ok, detail)


def rules(g):
    """Each rule is checked on every element it applies to."""
    by_id = g.extra["by_id"]
    seq = [e for e in g.edges if e["type"] == "sequenceFlow"]
    inc, out = defaultdict(int), defaultdict(int)
    for e in seq:
        out[e["source"]] += 1
        inc[e["target"]] += 1
    checks = []
    for nid, el in by_id.items():
        tag = local(el)
        if tag == "startEvent":
            checks.append(_c("start_no_incoming", nid, inc[nid] == 0, f"{inc[nid]} incoming"))
            checks.append(_c("start_has_outgoing", nid, out[nid] > 0, f"{out[nid]} outgoing"))
        elif tag == "endEvent":
            checks.append(_c("end_no_outgoing", nid, out[nid] == 0, f"{out[nid]} outgoing"))
        elif tag == "boundaryEvent":
            comp = any(isinstance(c.tag, str) and local(c) == "compensateEventDefinition" for c in el)
            checks.append(_c("boundary_no_incoming", nid, inc[nid] == 0, f"{inc[nid]} incoming"))
            checks.append(_c("boundary_has_outgoing", nid, out[nid] == 0 if comp else out[nid] > 0,
                             f"{out[nid]} outgoing" + (" (compensation)" if comp else "")))
        elif tag in GATEWAYS:
            checks.append(_c("gateway_merge_or_split", nid, inc[nid] > 1 or out[nid] > 1,
                             f"{inc[nid]} incoming, {out[nid]} outgoing"))
    for e in seq:
        s, t = by_id.get(e["source"]), by_id.get(e["target"])
        ends_ok = all(x is not None and local(x) in FLOW_NODES for x in (s, t))
        checks.append(_c("sequence_flow_ends", e["id"], ends_ok,
                         f"{local(s) if s is not None else e['source']} -> {local(t) if t is not None else e['target']}"))
        if s is not None and t is not None:
            checks.append(_c("sequence_flow_one_pool", e["id"],
                             g.extra["process"].get(e["source"]) == g.extra["process"].get(e["target"])))
            checks.append(_c("sequence_flow_subprocess_boundary", e["id"],
                             g.extra["container"].get(e["source"]) == g.extra["container"].get(e["target"])))
    for e in (x for x in g.edges if x["type"] == "messageFlow"):
        s, t = by_id.get(e["source"]), by_id.get(e["target"])
        ends_ok = all(x is not None and local(x) in ACTIVITIES | EVENTS | {"participant"} for x in (s, t))
        checks.append(_c("message_flow_ends", e["id"], ends_ok,
                         f"{local(s) if s is not None else e['source']} -> {local(t) if t is not None else e['target']}"))
        if s is not None and t is not None:
            ps, pt = g.extra["participant"].get(e["source"]), g.extra["participant"].get(e["target"])
            checks.append(_c("message_flow_separate_pools", e["id"], ps is not None and pt is not None and ps != pt,
                             f"pools {ps} -> {pt}"))
    return checks
