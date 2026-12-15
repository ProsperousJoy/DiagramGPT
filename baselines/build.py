"""JSON baseline: build the native XML file from the model's JSON list of elements and relationships.

Input (from common.json_system_prompt):
  {"elements": [{"id", "type", "details": [...], "label", "parent"}], "relationships": [{"id", "type", "details",
   "source", "target", "label"}]}
Output: BPMN 2.0 XML with BPMN DI, ArchiMate exchange XML with one view, or UML XMI. Positions come from a simple
layered layout (rank = longest path along relationships; containers enclose their contents).
For UML, the XMI property that owns each child (packagedElement, subvertex, node, ...) is looked up in UML.xmi: the
most specific composite property of the owner's metaclass (or its supertypes) whose type the child is a kind of.
"""
import re
from collections import defaultdict
from functools import lru_cache

from lxml import etree

import common as C
from xmlscore import archimate, bpmn, uml

SIZE = {"event": (36, 36), "gateway": (50, 50), "data": (36, 50), "default": (120, 70)}


def _xid(s, prefix="id-"):
    s = re.sub(r"[^A-Za-z0-9_.-]", "_", str(s))
    return s if re.match(r"[A-Za-z_]", s) else prefix + s


def clean_input(d, language):
    """Keep well-formed entries; ids made XML-safe and unique; parents that do not exist or loop are dropped."""
    allowed_e, allowed_r = (set(x) for x in C.types(language))
    els, seen = {}, set()
    for k, e in enumerate(d.get("elements") or []):
        if not isinstance(e, dict) or e.get("type") not in allowed_e:
            continue
        i = _xid(e.get("id") or f"e{k}")
        while i in seen:
            i += "_"
        seen.add(i)
        els[i] = {"id": i, "orig": str(e.get("id")), "type": e["type"],
                  "details": [str(x) for x in (e.get("details") or []) if isinstance(x, (str, int))],
                  "label": str(e.get("label") or ""), "parent": e.get("parent")}
    orig = {e["orig"]: i for i, e in els.items()}
    for e in els.values():
        e["parent"] = orig.get(str(e["parent"])) if e["parent"] is not None else None
        if e["parent"] == e["id"]:
            e["parent"] = None
    for e in els.values():  # break parent cycles
        chain, p = {e["id"]}, e["parent"]
        while p is not None:
            if p in chain:
                e["parent"] = None
                break
            chain.add(p)
            p = els[p]["parent"]
    rels = []
    for k, r in enumerate(d.get("relationships") or []):
        if not isinstance(r, dict) or r.get("type") not in allowed_r:
            continue
        s, t = orig.get(str(r.get("source"))), orig.get(str(r.get("target")))
        if s is None or t is None:
            continue
        rels.append({"id": _xid(f"r{k}_{r.get('id', '')}"), "orig": str(r.get("id")), "type": r["type"],
                     "details": [str(x) for x in (r.get("details") or []) if isinstance(x, (str, int))],
                     "source": s, "target": t, "label": str(r.get("label") or "")})
    return els, rels


def layout(els, rels, size):
    """{id: [x, y, w, h]}: leaves in bands (one per chain of containers), columns by rank; containers enclose them."""
    children = defaultdict(list)
    for i, e in els.items():
        if e["parent"]:
            children[e["parent"]].append(i)
    leaves = [i for i in els if not children[i]]
    succ = defaultdict(list)
    for r in rels:
        succ[r["source"]].append(r["target"])
    rank, state = {}, {}

    def visit(i):  # longest path from the sources, ignoring back edges
        if state.get(i) == 1:
            return 0
        if i in rank:
            return rank[i]
        state[i] = 1
        rank[i] = 0
        for p in (r["source"] for r in rels if r["target"] == i):
            if state.get(p) != 1:
                rank[i] = max(rank[i], visit(p) + 1)
        state[i] = 2
        return rank[i]
    for i in els:
        visit(i)

    def chain(i):
        c, p = [], els[i]["parent"]
        while p:
            c.insert(0, p)
            p = els[p]["parent"]
        return tuple(c)
    bands = []
    for i in leaves:
        if chain(i) not in bands:
            bands.append(chain(i))
    box, y = {}, 40
    for band in bands:
        members = [i for i in leaves if chain(i) == band]
        stack = defaultdict(int)
        depth = len(band)
        for i in sorted(members, key=lambda x: rank[x]):
            w, h = size(els[i])
            box[i] = [80 + 40 * depth + rank[i] * 190, y + 40 + stack[rank[i]] * 110, w, h]
            stack[rank[i]] += 1
        y += max(stack.values() or [1]) * 110 + 60

    def enclose(i, depth=0):
        if i in box:
            return box[i]
        kids = [enclose(c, depth + 1) for c in children[i]]
        if not kids:
            box[i] = [40, y + 40, *size(els[i])]
            return box[i]
        x0, y0 = min(k[0] for k in kids) - 30, min(k[1] for k in kids) - 30
        x1, y1 = max(k[0] + k[2] for k in kids) + 30, max(k[1] + k[3] for k in kids) + 30
        box[i] = [x0, y0, x1 - x0, y1 - y0]
        return box[i]
    for i in els:
        enclose(i)
    if box:  # keep every coordinate positive (the ArchiMate schema requires it)
        dx = max(0, 20 - min(b[0] for b in box.values()))
        dy = max(0, 20 - min(b[1] for b in box.values()))
        for b in box.values():
            b[0] += dx
            b[1] += dy
    return box


def _center(b):
    return b[0] + b[2] / 2, b[1] + b[3] / 2


# ---------------------------------------------------------------- BPMN
def to_bpmn(d):
    B, DI, DC, DIW = C.NS["bpmn"], C.NS["bpmndi"], C.NS["dc"], C.NS["di"]
    q = lambda n, t: f"{{{n}}}{t}"  # noqa: E731
    els, rels = clean_input(d, "bpmn")
    kindof = lambda t: bpmn.kind(t)  # noqa: E731

    def size(e):
        k = kindof(e["type"])
        if k == "tEvent":
            return SIZE["event"]
        if k == "tGateway":
            return SIZE["gateway"]
        if e["type"] in ("dataObjectReference", "dataStoreReference"):
            return SIZE["data"]
        return SIZE["default"]
    # boundary events sit on their activity: lay out without them, then place them
    boundary = {i for i, e in els.items() if e["type"] == "boundaryEvent"}
    plain = {i: e for i, e in els.items() if i not in boundary}
    for e in plain.values():
        if e["parent"] in boundary:
            e["parent"] = None
    box = layout(plain, [r for r in rels if r["source"] in plain and r["target"] in plain], size)
    for k, i in enumerate(sorted(boundary)):
        a = box.get(els[i]["parent"])
        box[i] = [a[0] + a[2] - 50, a[1] + a[3] - 18, 36, 36] if a else [40 + 50 * k, 20, 36, 36]

    root = etree.Element(q(B, "definitions"), nsmap={"bpmn": B, "bpmndi": DI, "dc": DC, "di": DIW},
                         id="Definitions_1", targetNamespace="http://example.org/bpmn")

    def pool_of(i):
        e = els.get(i)
        while e is not None:
            if e["type"] == "participant":
                return e["id"]
            e = els.get(e["parent"])
        return None
    participants = [i for i, e in els.items() if e["type"] == "participant"]
    proc_of = {p: f"Process_{p}" for p in participants}
    needs_collab = bool(participants) or any(r["type"] == "messageFlow" for r in rels)
    pools = participants + [None]
    procs, containers = {}, {}
    # elements per process
    for p in pools:
        procs[p] = etree.Element(q(B, "process"), id=proc_of.get(p, "Process_1"), isExecutable="false")
    # categories for groups
    group_cv = {}
    for i, e in els.items():
        if e["type"] == "group":
            cat = etree.SubElement(root, q(B, "category"), id=f"Category_{i}")
            etree.SubElement(cat, q(B, "categoryValue"), id=f"CV_{i}", value=e["label"])
            group_cv[i] = f"CV_{i}"
    collab = etree.SubElement(root, q(B, "collaboration"), id="Collaboration_1") if needs_collab else None
    if collab is not None:
        for p in participants:
            etree.SubElement(collab, q(B, "participant"), id=p, name=els[p]["label"], processRef=proc_of[p])

    def owner_container(i):
        """The subProcess (or process) element an element is written in."""
        e, p = els[i], els[i]["parent"]
        if e["type"] == "boundaryEvent":
            p = els[p]["parent"] if p in els else None
        while p and els[p]["type"] not in bpmn.CONTAINERS:
            p = els[p]["parent"]
        if p:
            return p
        b = pool_of(e["parent"] if e["type"] == "boundaryEvent" else i)
        return ("process", b)

    flow_parts = defaultdict(list)   # container key -> elements (flow elements)
    art_parts = defaultdict(list)    # container key -> artifacts
    made = {}
    order = list(els)
    written = set()  # relationships written to the file (each gets a BPMNEdge)
    # create flow node elements (subProcesses first so children can go in)
    io = defaultdict(lambda: {"dataInput": [], "dataOutput": []})  # process-level data inputs/outputs per pool
    conversations = []
    for i in order:
        e = els[i]
        if e["type"] in ("participant", "lane", "group"):
            continue
        if e["type"] in ("dataInput", "dataOutput"):
            io[pool_of(i)][e["type"]].append(i)
            continue
        if e["type"] in bpmn.CONVERSATIONS:
            conversations.append(i)
            made[i] = etree.Element(q(B, e["type"]), id=i, name=e["label"])
            continue
        attrs = {"id": i}
        if e["type"] != "textAnnotation":
            attrs["name"] = e["label"]
        el = etree.Element(q(B, e["type"]), **attrs)
        if e["type"] == "textAnnotation":
            etree.SubElement(el, q(B, "text")).text = e["label"]
        if e["type"] == "boundaryEvent" and e["parent"] in els:
            el.set("attachedToRef", e["parent"])
        for det in e["details"]:
            if det == "cancelActivity=false" and e["type"] == "boundaryEvent":
                el.set("cancelActivity", "false")
            if det == "isInterrupting=false" and e["type"] == "startEvent":
                el.set("isInterrupting", "false")
        made[i] = el
        key = owner_container(i)
        (art_parts if e["type"] == "textAnnotation" else flow_parts)[key].append(i)
    for i, e in els.items():
        if e["type"] == "group":
            g = etree.Element(q(B, "group"), id=i, categoryValueRef=group_cv[i])
            made[i] = g
            art_parts[("process", pool_of(i))].append(i)
    # data associations live inside the activity: property placeholder + association
    in_assoc, out_assoc = defaultdict(list), defaultdict(list)
    for r in rels:
        if r["type"] == "dataInputAssociation":
            in_assoc[r["target"]].append(r)
        elif r["type"] == "dataOutputAssociation":
            out_assoc[r["source"]].append(r)
    for i, el in made.items():
        e = els[i]
        if kindof(e["type"]) == "tActivity":
            if in_assoc[i]:
                etree.SubElement(el, q(B, "property"), id=f"Property_{i}", name="__targetRef_placeholder")
            for r in in_assoc[i]:
                a = etree.SubElement(el, q(B, "dataInputAssociation"), id=r["id"])
                etree.SubElement(a, q(B, "sourceRef")).text = r["source"]
                etree.SubElement(a, q(B, "targetRef")).text = f"Property_{i}"
                written.add(r["id"])
            for r in out_assoc[i]:
                a = etree.SubElement(el, q(B, "dataOutputAssociation"), id=r["id"])
                etree.SubElement(a, q(B, "targetRef")).text = r["target"]
                written.add(r["id"])
        if kindof(e["type"]) == "tEvent":
            for det in e["details"]:
                if det.endswith("EventDefinition") and re.fullmatch(r"[a-zA-Z]+", det):
                    ed = etree.SubElement(el, q(B, det), id=f"{i}_{det}")
                    if det == "conditionalEventDefinition":  # Semantic.xsd: <condition> is required
                        etree.SubElement(ed, q(B, "condition"))
                    if det == "linkEventDefinition":  # Semantic.xsd: name is required
                        ed.set("name", e["label"] or i)
    # sequence flows in the container of their source; data objects next to their references
    for r in rels:
        if r["type"] == "sequenceFlow":
            f = etree.Element(q(B, "sequenceFlow"), id=r["id"], sourceRef=r["source"], targetRef=r["target"])
            if r["label"]:
                f.set("name", r["label"])
            made[r["id"]] = f
            written.add(r["id"])
            flow_parts[owner_container(r["source"])].append(r["id"])
    for i, e in els.items():
        if e["type"] == "dataObjectReference":
            do = etree.Element(q(B, "dataObject"), id=f"DataObject_{i}")
            made[f"DataObject_{i}"] = do
            made[i].set("dataObjectRef", f"DataObject_{i}")
            flow_parts[owner_container(i)].append(f"DataObject_{i}")
    for r in rels:
        if r["type"] == "association":
            a = etree.Element(q(B, "association"), id=r["id"], sourceRef=r["source"], targetRef=r["target"])
            made[r["id"]] = a
            written.add(r["id"])
            art_parts[("process", pool_of(r["source"]))].append(r["id"])
    # assemble containers: laneSet, flow elements, artifacts (Semantic.xsd order)
    for p in pools:  # Semantic.xsd: ioSpecification comes first in a process; inputSet and outputSet are required
        if io[p]["dataInput"] or io[p]["dataOutput"]:
            spec = etree.SubElement(procs[p], q(B, "ioSpecification"), id=f"IO_{p or 1}")
            for kind_ in ("dataInput", "dataOutput"):
                for i in io[p][kind_]:
                    etree.SubElement(spec, q(B, kind_), id=i, name=els[i]["label"])
            for set_, refs_, kind_ in (("inputSet", "dataInputRefs", "dataInput"), ("outputSet", "dataOutputRefs", "dataOutput")):
                s_ = etree.SubElement(spec, q(B, set_), id=f"{set_}_{p or 1}")
                for i in io[p][kind_]:
                    etree.SubElement(s_, q(B, refs_)).text = i
    for p in pools:
        lanes = [i for i, e in els.items() if e["type"] == "lane" and pool_of(i) == p and els[i]["parent"] and
                 els[els[i]["parent"]]["type"] == "participant"] if p else \
                [i for i, e in els.items() if e["type"] == "lane" and pool_of(i) is None and
                 not (e["parent"] and els[e["parent"]]["type"] == "lane")]
        if lanes:
            ls = etree.SubElement(procs[p], q(B, "laneSet"), id=f"LaneSet_{p or 1}")

            def add_lane(parent_el, lid):
                ln = etree.SubElement(parent_el, q(B, "lane"), id=lid, name=els[lid]["label"])
                for i, e in els.items():
                    if e["parent"] == lid and e["type"] not in ("lane", "participant") and \
                            bpmn.kind(e["type"]) in ("tActivity", "tEvent", "tGateway"):
                        etree.SubElement(ln, q(B, "flowNodeRef")).text = i
                sub = [i for i, e in els.items() if e["type"] == "lane" and e["parent"] == lid]
                if sub:
                    cls = etree.SubElement(ln, q(B, "childLaneSet"), id=f"LaneSet_{lid}")
                    for s in sub:
                        add_lane(cls, s)
            for lid in lanes:
                add_lane(ls, lid)

    def fill(container_el, key):
        for i in flow_parts.get(key, []):
            container_el.append(made[i])
        for i in art_parts.get(key, []):
            container_el.append(made[i])
    for p in pools:
        fill(procs[p], ("process", p))
    for i in list(made):
        if i in els and els[i]["type"] in bpmn.CONTAINERS:
            fill(made[i], i)
    for p in pools:
        if p is not None or len(procs[p]) or collab is None:
            root.append(procs[p])
    if (conversations or any(r["type"] == "conversationLink" for r in rels)) and collab is None:
        collab = etree.Element(q(B, "collaboration"), id="Collaboration_1")
        root.insert(0, collab)
    if collab is not None:
        for r in rels:
            if r["type"] == "messageFlow":
                m = etree.SubElement(collab, q(B, "messageFlow"), id=r["id"], sourceRef=r["source"], targetRef=r["target"])
                written.add(r["id"])
                if r["label"]:
                    m.set("name", r["label"])
    if collab is not None:  # Semantic.xsd order in a collaboration: ..., messageFlow, artifact, conversationNode, ..., conversationLink
        for i in conversations:
            collab.append(made[i])
        for r in rels:
            if r["type"] == "conversationLink":
                etree.SubElement(collab, q(B, "conversationLink"), id=r["id"], sourceRef=r["source"], targetRef=r["target"])
                written.add(r["id"])
    # diagram
    dg = etree.SubElement(root, q(DI, "BPMNDiagram"), id="Diagram_1")
    plane_ref = "Collaboration_1" if collab is not None else (procs[None].get("id"))
    pl = etree.SubElement(dg, q(DI, "BPMNPlane"), id="Plane_1", bpmnElement=plane_ref)
    for i, e in els.items():
        b = box.get(i)
        if not b:
            continue
        sh = etree.SubElement(pl, q(DI, "BPMNShape"), id=f"{i}_di", bpmnElement=i)
        if e["type"] in ("participant", "lane"):
            sh.set("isHorizontal", "true")
        etree.SubElement(sh, q(DC, "Bounds"), x=f"{b[0]:.0f}", y=f"{b[1]:.0f}", width=f"{b[2]:.0f}", height=f"{b[3]:.0f}")
    for r in rels:
        s, t = box.get(r["source"]), box.get(r["target"])
        if not s or not t or r["id"] not in written:
            continue
        ed = etree.SubElement(pl, q(DI, "BPMNEdge"), id=f"{r['id']}_di", bpmnElement=r["id"])
        for x, y in (_center(s), _center(t)):
            etree.SubElement(ed, q(DIW, "waypoint"), x=f"{x:.0f}", y=f"{y:.0f}")
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", pretty_print=True).decode()


# ---------------------------------------------------------------- ArchiMate
def to_archimate(d, title="view"):
    A, XSI = C.NS["arch"], C.NS["xsi"]
    els, rels = clean_input(d, "archimate")
    box = layout(els, rels, lambda e: (140, 60))
    root = etree.Element(f"{{{A}}}model", nsmap={None: A, "xsi": XSI}, identifier="id-model")
    lang = "{http://www.w3.org/XML/1998/namespace}lang"
    etree.SubElement(root, f"{{{A}}}name", {lang: "en"}).text = title
    real = {i: e for i, e in els.items() if e["type"] not in ("Container", "Label")}
    if real:
        xe = etree.SubElement(root, f"{{{A}}}elements")
        for i, e in real.items():
            el = etree.SubElement(xe, f"{{{A}}}element", {"identifier": i, f"{{{XSI}}}type": e["type"]})
            etree.SubElement(el, f"{{{A}}}name", {lang: "en"}).text = e["label"]
    rels = [r for r in rels if r["source"] in real and r["target"] in real]
    if rels:
        xr = etree.SubElement(root, f"{{{A}}}relationships")
        for r in rels:
            rel = etree.SubElement(xr, f"{{{A}}}relationship", {"identifier": r["id"], "source": r["source"],
                                                                "target": r["target"], f"{{{XSI}}}type": r["type"]})
            for det in r["details"]:
                k, _, v = det.partition("=")
                if (r["type"], k) in (("Access", "accessType"), ("Association", "isDirected")) and v:
                    rel.set(k, v)
            if r["label"]:
                etree.SubElement(rel, f"{{{A}}}name", {lang: "en"}).text = r["label"]
    view = etree.SubElement(etree.SubElement(etree.SubElement(root, f"{{{A}}}views"), f"{{{A}}}diagrams"),
                            f"{{{A}}}view", {"identifier": "id-view", f"{{{XSI}}}type": "Diagram"})
    etree.SubElement(view, f"{{{A}}}name", {lang: "en"}).text = title
    nodes = {}

    def add(parent_el, i):
        e, b = els[i], box[i]
        attrs = {"identifier": f"n-{i}", "x": f"{b[0]:.0f}", "y": f"{b[1]:.0f}", "w": f"{b[2]:.0f}", "h": f"{b[3]:.0f}"}
        if i in real:
            attrs.update({"elementRef": i, f"{{{XSI}}}type": "Element"})
        else:
            attrs[f"{{{XSI}}}type"] = e["type"]
        n = etree.SubElement(parent_el, f"{{{A}}}node", attrs)
        if i not in real:
            etree.SubElement(n, f"{{{A}}}label", {lang: "en"}).text = e["label"]
        nodes[i] = n
        for c in [c for c, x in els.items() if x["parent"] == i]:
            add(n, c)
    for i, e in els.items():
        if e["parent"] is None:
            add(view, i)
    for r in rels:
        etree.SubElement(view, f"{{{A}}}connection", {"identifier": f"c-{r['id']}", "relationshipRef": r["id"],
                                                      f"{{{XSI}}}type": "Relationship", "source": f"n-{r['source']}",
                                                      "target": f"n-{r['target']}"})
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", pretty_print=True).decode()


# ---------------------------------------------------------------- UML
@lru_cache(maxsize=None)
def composite_features():
    """{owner metaclass: [(property name, type metaclass)]} for the composite, non-derived properties of UML.xmi."""
    r = etree.parse(str(uml.UML_XMI)).getroot()
    out = defaultdict(list)
    for cls in r.iter("packagedElement"):
        if uml.xattr(cls, "type") != "uml:Class":
            continue
        for a in cls.findall("ownedAttribute"):
            if a.get("aggregation") == "composite" and a.get("isDerived") != "true" and a.get("isDerivedUnion") != "true" \
                    and a.get("isReadOnly") != "true" and a.get("type"):
                out[cls.get("name")].append((a.get("name"), a.get("type")))
    return out


def feature(owner_mc, child_mc):
    """The most specific composite property of owner_mc (or a supertype) whose type child_mc is a kind of."""
    _, ancestors, _ = uml.metamodel()
    best = None
    for o in [owner_mc] + sorted(ancestors.get(owner_mc, ())):
        for name, typ in composite_features().get(o, ()):
            if uml.kind_of(child_mc, typ):
                spec = len(ancestors.get(typ, ()))
                if best is None or spec > best[0]:
                    best = (spec, name)
    return best[1] if best else None


def to_uml(d, title="model"):
    X, U = C.NS["xmi"], C.NS["uml"]
    els, rels = clean_input(d, "uml")
    XID, XT = f"{{{X}}}id", f"{{{X}}}type"
    root = etree.Element(f"{{{U}}}Model", nsmap={"xmi": X, "uml": U}, name=title)
    root.set(f"{{{X}}}version", "20131001")
    root.set(XID, "model")
    made = {"model": root}
    mc_of = {"model": "Model"}

    def place(i, done=()):
        if i in made:
            return made[i]
        e = els[i]
        owner = e["parent"] if e["parent"] in els and e["parent"] not in done else None
        in_partition = None
        if owner and els[owner]["type"] == "ActivityPartition" and e["type"] != "ActivityPartition":
            # an action in a partition is owned by the activity; the partition lists it (ActivityPartition.node)
            in_partition, owner = owner, els[owner]["parent"] if els[owner]["parent"] in els else None
        owner_el = place(owner, done + (i,)) if owner else root
        owner_mc = els[owner]["type"] if owner else "Model"
        f = feature(owner_mc, e["type"])
        if f is None and owner:  # no property fits: put it in the model
            owner_el, f = root, feature("Model", e["type"]) or "packagedElement"
        el = etree.SubElement(owner_el, f or "packagedElement", {XT: f"uml:{e['type']}", XID: i})
        if e["type"] == "Comment":
            el.set("body", e["label"])
        elif e["label"]:
            el.set("name", e["label"])
        for det in e["details"]:
            k, _, v = det.partition("=")
            if e["type"] == "Pseudostate" and k == "kind" and v:
                el.set("kind", v)
        if in_partition:
            part = place(in_partition, done + (i,))
            part.set("node", " ".join(x for x in (part.get("node") or "").split() + [i]))
        made[i], mc_of[i] = el, e["type"]
        return el
    for i in els:
        place(i)

    def ancestor_of(i, mc):
        """The nearest element of metaclass mc at or above element i, else the model (never None)."""
        el = made.get(i)
        while el is not None:
            if uml.metaclass(el) and uml.kind_of(uml.metaclass(el), mc):
                return el
            el = el.getparent()
        return root

    for k, r in enumerate(rels):
        t, s, g, rid = r["type"], r["source"], r["target"], r["id"]
        new = lambda parent, prop, **a: etree.SubElement(parent, prop, {XT: f"uml:{t}", XID: rid, **a})  # noqa: E731
        if t == "Generalization":
            new(made[s], "generalization", general=g)
        elif t in ("Association", "CommunicationPath", "AssociationClass", "Extension"):
            pkg = ancestor_of(s, "Package")
            cls = None
            if t == "AssociationClass":
                # the association class is also a class: the Class element with the relationship's id, or else the
                # one Class element with the relationship's label, becomes the AssociationClass itself
                same = [i for i, e in els.items() if e["type"] == "Class" and e["orig"] == r["orig"]]
                named = [i for i, e in els.items() if e["type"] == "Class" and r["label"] and e["label"] == r["label"]]
                pick = same or (named if len(named) == 1 else [])
                cls = made.get(pick[0]) if pick else None
            if cls is not None:
                rid = cls.get(XID)
                cls.set(XT, "uml:AssociationClass")
                cls.set("memberEnd", f"{rid}_src {rid}_tgt")
                a = cls
            else:
                a = new(pkg, "packagedElement", memberEnd=f"{rid}_src {rid}_tgt")
            for end, typ in ((f"{rid}_src", s), (f"{rid}_tgt", g)):
                p = etree.SubElement(a, "ownedEnd", {XT: "uml:Property", XID: end, "type": typ, "association": rid})
                if end.endswith("_tgt"):
                    for det in r["details"]:
                        kk, _, v = det.partition("=")
                        if kk == "aggregation" and v in ("composite", "shared"):
                            p.set("aggregation", v)
            if r["label"]:
                a.set("name", r["label"])
        elif t in ("Dependency", "Usage", "Abstraction", "Realization", "Substitution", "Manifestation"):
            new(ancestor_of(s, "Package"), "packagedElement", client=s, supplier=g)
        elif t == "InformationFlow":
            new(ancestor_of(s, "Package"), "packagedElement", informationSource=s, informationTarget=g)
        elif t == "InterfaceRealization":
            new(made[s], "interfaceRealization", client=s, supplier=g, contract=g)
        elif t == "ComponentRealization":
            new(made[g], "realization", realizingClassifier=s, abstraction=g)
        elif t == "Include":
            new(made[s], "include", addition=g)
        elif t == "Extend":
            new(made[s], "extend", extendedCase=g)
        elif t == "Transition":
            region = ancestor_of(s, "Region")
            if region is root:
                sm = ancestor_of(s, "StateMachine")
                if sm is not root:
                    region = etree.SubElement(sm, "region", {XT: "uml:Region", XID: f"Region_{rid}"})
            new(region, "transition", source=s, target=g)
        elif t in ("ControlFlow", "ObjectFlow"):
            new(ancestor_of(s, "Activity"), "edge", source=s, target=g)
        elif t == "Message":
            inter = ancestor_of(s, "Interaction")
            m = new(inter, "message", sendEvent=f"{rid}_send", receiveEvent=f"{rid}_recv")
            for det in r["details"]:
                kk, _, v = det.partition("=")
                if kk == "messageSort" and v:
                    m.set("messageSort", v)
            if r["label"]:
                m.set("name", r["label"])
            for ev, ll in ((f"{rid}_send", s), (f"{rid}_recv", g)):
                etree.SubElement(inter, "fragment", {XT: "uml:MessageOccurrenceSpecification", XID: ev, "covered": ll,
                                                     "message": rid})
        elif t == "Connector":
            c = new(ancestor_of(s, "StructuredClassifier"), "ownedConnector")
            for n, role in enumerate((s, g)):
                etree.SubElement(c, "end", {XT: "uml:ConnectorEnd", XID: f"{rid}_end{n}", "role": role})
        elif t == "Deployment":
            new(made[s], "deployment", client=s, supplier=g, deployedArtifact=g)
        if r["label"] and t not in ("Association", "CommunicationPath", "AssociationClass", "Extension", "Message"):
            made_rel = next((x for x in root.iter() if x.get(XID) == rid), None)
            if made_rel is not None:
                made_rel.set("name", r["label"])
    return etree.tostring(root, xml_declaration=True, encoding="UTF-8", pretty_print=True).decode()


def build(language, d, title="diagram"):
    if language == "bpmn":
        return to_bpmn(d)
    if language == "archimate":
        return to_archimate(d, title)
    return to_uml(d, title)
