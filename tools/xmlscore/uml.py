"""UML models in XMI read as written (Eclipse UML2 .uml files and OMG XMI), diagrams from Papyrus .notation files,
and well-formedness rules quoted from the OMG's UML.xmi (UML 2.5.1, formal/2017-12-05).

Reading. Metaclass names come from xmi:type ("uml:Class" -> "Class"), ids are xmi:id; nothing is renamed.
- Which metaclasses count as diagram elements (for references and outputs alike): those whose elements real diagrams
  draw in most models (median share >= 1/2 over the Papyrus models in data/sources, each model one vote;
  schema/rules/uml/drawn_metaclasses.json, written by tools/build_uml_drawn.py). E.g. State, Lifeline, ControlFlow are
  in; MessageOccurrenceSpecification and Property (mostly undrawn association ends) are out.
- Reference diagram (Papyrus): nodes = the model elements of those metaclasses the diagram's shapes show
  (notation:Shape/Node with <element href="model.uml#id">); edges = the relationships its connectors show.
- Model output (XMI without a diagram): nodes = all its elements of those metaclasses, except the file's top-level
  Model/Package; edges = its relationships of those metaclasses.
- Node type = metaclass; Pseudostate adds its kind (default "initial"), Message adds messageSort (default "synchCall"),
  Association adds the aggregation of its ends when it is not "none" (defaults from UML.xmi): each changes the symbol.
- Edge ends, from the UML 2.5.1 metamodel properties: Generalization: owner -> general; Association, Extension,
  CommunicationPath, AssociationClass: the types of the memberEnds (undirected); Dependency, Usage, Abstraction,
  Realization, Substitution, Manifestation: client -> supplier; InterfaceRealization: owner -> contract;
  ComponentRealization: realizingClassifier -> owner; Include: owner -> addition; Extend: owner -> extendedCase;
  Transition, ControlFlow, ObjectFlow: source -> target; Message: the lifeline its sendEvent covers -> the lifeline its
  receiveEvent covers; Connector: the roles of its ends (undirected); InformationFlow: informationSource ->
  informationTarget; Deployment: owner -> deployedArtifact.
- Nesting: an element and the nearest element above it in the XMI that is also a node.
- No geometry: Papyrus stores positions relative to compartments and model outputs have none, so UML layout is not scored.
"""
import json
from collections import defaultdict
from pathlib import Path

from lxml import etree

from .common import ROOT, RULES, Graph, check, clean, elements, local, ns, parse

UML_XMI = ROOT / "data" / "sources" / "uml" / "omg-uml-2.5.1" / "files" / "UML.xmi"
DRAWN = RULES / "uml" / "drawn_metaclasses.json"
SPEC = "OMG UML 2.5.1 (formal/2017-12-05), UML.xmi"

EDGE_METACLASSES = {"Generalization", "Association", "Extension", "CommunicationPath", "AssociationClass",
                    "Dependency", "Usage", "Abstraction", "Realization", "Substitution", "Manifestation",
                    "InterfaceRealization", "ComponentRealization", "Include", "Extend", "Transition", "ControlFlow",
                    "ObjectFlow", "Message", "Connector", "InformationFlow", "Deployment"}
ASSOCIATIONS = {"Association", "Extension", "CommunicationPath", "AssociationClass"}


def is_uml_ns(uri):
    return bool(uri) and ("eclipse.org/uml2" in uri or "omg.org/spec/UML" in uri)


def xattr(el, name):
    """An XMI attribute (xmi:id, xmi:type, xmi:idref) whatever XMI namespace version the file uses."""
    for k, v in el.attrib.items():
        if k.startswith("{") and k.endswith("}" + name) and "XMI" in k.upper():
            return v
    return None


def metaclass(el):
    t = xattr(el, "type")
    if t and ":" in t:
        prefix, name = t.split(":", 1)
        return name if is_uml_ns(el.nsmap.get(prefix)) else None
    return local(el) if is_uml_ns(ns(el)) else None


def refs(el, prop):
    """Ids an element references through a property: an attribute value (space separated) or child elements with
    href (the part after '#') or xmi:idref."""
    if el is None:
        return []
    out = (el.get(prop) or "").split()
    for c in el.findall(prop):
        h, i = c.get("href"), xattr(c, "idref")
        if h:
            out.append(h.split("#")[-1])
        elif i:
            out.append(i)
    return out


def _first(el, prop):
    r = refs(el, prop)
    return r[0] if r else None


def _label(el):
    if metaclass(el) == "Comment":
        b = el.get("body")
        if b is None:
            bb = el.find("body")
            b = bb.text if bb is not None else ""
        return clean(b)
    return clean(el.get("name"))


def node_type(el, mc):
    if mc == "Pseudostate":
        return f"Pseudostate|kind={el.get('kind') or 'initial'}"
    return mc


def edge(el, mc, by_id):
    """(type, source, target) of a relationship element, or None."""
    parent = el.getparent()
    owner = xattr(parent, "id") if parent is not None else None
    if mc == "Generalization":
        return mc, owner, _first(el, "general")
    if mc in ASSOCIATIONS:
        ends = [by_id.get(e) for e in refs(el, "memberEnd")]
        types = [_first(e, "type") for e in ends] + [None, None]
        aggs = sorted({e.get("aggregation") for e in ends if e is not None and e.get("aggregation") not in (None, "none")})
        t = mc + ("|aggregation=" + "+".join(aggs) if aggs else "")
        return t, types[0], types[1]
    if mc in ("Dependency", "Usage", "Abstraction", "Realization", "Substitution", "Manifestation"):
        return mc, _first(el, "client") or owner, _first(el, "supplier")
    if mc == "InterfaceRealization":
        return mc, _first(el, "client") or owner, _first(el, "contract") or _first(el, "supplier")
    if mc == "ComponentRealization":
        return mc, _first(el, "realizingClassifier") or _first(el, "client"), _first(el, "abstraction") or owner
    if mc == "Include":
        return mc, owner, _first(el, "addition")
    if mc == "Extend":
        return mc, owner, _first(el, "extendedCase")
    if mc in ("Transition", "ControlFlow", "ObjectFlow"):
        return mc, _first(el, "source"), _first(el, "target")
    if mc == "Message":
        def lifeline(ev):
            return _first(by_id.get(ev), "covered") if ev else None
        return (f"Message|messageSort={el.get('messageSort') or 'synchCall'}",
                lifeline(_first(el, "sendEvent")), lifeline(_first(el, "receiveEvent")))
    if mc == "Connector":
        roles = [_first(end, "role") for end in el.findall("end")] + [None, None]
        return mc, roles[0], roles[1]
    if mc == "InformationFlow":
        return mc, _first(el, "informationSource"), _first(el, "informationTarget")
    if mc == "Deployment":
        return mc, owner, _first(el, "deployedArtifact")
    return None


def index(roots):
    by_id = {}
    for r in roots:
        for el in elements(r):
            i = xattr(el, "id")
            if i and metaclass(el):
                by_id.setdefault(i, el)
    return by_id


def _nest(g, by_id):
    for nid in g.nodes:
        el = by_id.get(nid)
        anc = el.getparent() if el is not None else None
        while anc is not None:
            aid = xattr(anc, "id")
            if aid in g.nodes and aid != nid:
                g.nesting.add((aid, nid))
                break
            anc = anc.getparent()


def _all_edges(by_id):
    out = []
    for i, el in by_id.items():
        mc = metaclass(el)
        if mc in EDGE_METACLASSES:
            e = edge(el, mc, by_id)
            if e:
                out.append({"id": i, "metaclass": mc, "type": e[0], "source": e[1], "target": e[2], "el": el})
    return out


def load_drawn():
    if not DRAWN.exists():
        raise FileNotFoundError(f"{DRAWN} is missing: run python3 tools/build_uml_drawn.py")
    d = json.loads(DRAWN.read_text())
    return set(d["shapes"]), set(d["connectors"])


def read_xmi(path, shapes=None, connectors=None, attributes=False):
    """A model output: XMI with UML elements, no diagram.

    By default the metaclasses compared are the ones real diagrams draw (schema/rules/uml/drawn_metaclasses.json).
    For a task whose reference is PlantUML, score.py passes the node and edge metaclasses that kind of PlantUML
    diagram can express (plantuml.KINDS) as shapes/connectors; then
      - attributes=True (class diagrams) also reads owned attributes: Property elements owned by a classifier
        that are not association ends, nested under their owner;
      - an AssociationClass is read as an edge between its ends and also as a node of type "Class" with the same id,
        because PlantUML draws it as a class attached to an association;
      - edges are kept only when both ends are compared nodes;
      - a ControlFlow without a name takes the text of its guard as its label.
    """
    root = parse(path).getroot()
    by_id = index([root])
    override = shapes is not None
    if not override:
        shapes, connectors = load_drawn()
    g = Graph("uml")
    # the file's own top container (the uml:Model/Package that holds everything) is not a diagram element
    tops = [root] if metaclass(root) else [c for c in root if isinstance(c.tag, str) and metaclass(c)]
    top_ids = {xattr(t, "id") for t in tops if metaclass(t) in ("Model", "Package", "Profile")}
    subjects = _subjects(by_id) if override and "Subject" in shapes else set()
    for i, el in by_id.items():
        mc = metaclass(el)
        if i in subjects:
            g.nodes[i] = {"type": "Subject", "label": _label(el), "bounds": None}
            continue
        if override and mc == "AssociationClass" and "Class" in shapes:
            g.nodes[i] = {"type": "Class", "label": _label(el), "bounds": None}
            continue
        if mc in EDGE_METACLASSES or i in top_ids:
            continue
        if mc == "Property":
            if attributes and _is_attribute(el):
                g.nodes[i] = {"type": "Property", "label": _label(el), "bounds": None}
            continue
        if mc in shapes:
            g.nodes[i] = {"type": node_type(el, mc), "label": _label(el), "bounds": None}
    all_edges = _all_edges(by_id)
    for e in all_edges:
        if e["metaclass"] in connectors:
            if override and (e["source"] not in g.nodes or e["target"] not in g.nodes):
                continue
            label = _label(e["el"])
            if override and not label and e["metaclass"] in ("ControlFlow", "ObjectFlow"):
                label = _guard_text(e["el"])
            g.edges.append({"id": e["id"], "type": e["type"], "source": e["source"], "target": e["target"],
                            "label": label})
    _nest(g, by_id)
    if override:
        _nest_by_reference(g, by_id, all_edges)
        for i, el in by_id.items():  # a use case applies to its subjects (UseCase.subject)
            if i in g.nodes:
                for sub in refs(el, "subject"):
                    if sub in subjects:
                        g.nesting.add((sub, i))
    g.extra.update(by_id=by_id, all_edges=all_edges)
    return g


SUBJECT_CLASSIFIERS = {"Component", "Class", "Interface", "Collaboration", "Node", "Device", "Artifact"}


def _subjects(by_id):
    """Classifiers that are the subject (system boundary) of use cases: referenced by a UseCase's 'subject', or
    owning a UseCase (ownedUseCase). The scorer calls this role "Subject" (PlantUML draws it as a rectangle)."""
    out = set()
    for i, el in by_id.items():
        mc = metaclass(el)
        if mc == "UseCase":
            out.update(x for x in refs(el, "subject") if x in by_id and metaclass(by_id[x]) in SUBJECT_CLASSIFIERS)
        elif mc in SUBJECT_CLASSIFIERS and any(metaclass(c) == "UseCase" for c in el if isinstance(c.tag, str)):
            out.add(i)
    return out


def _nest_by_reference(g, by_id, all_edges):
    """Containment that XMI states by reference rather than by XML nesting: an activity node in a partition
    (ActivityPartition.node / ActivityNode.inPartition) and an artifact deployed on a node (Deployment)."""
    for i, el in by_id.items():
        mc = metaclass(el)
        if mc == "ActivityPartition" and i in g.nodes:
            for n in refs(el, "node"):
                if n in g.nodes:
                    g.nesting.add((i, n))
        elif i in g.nodes:
            for p in refs(el, "inPartition"):
                if p in g.nodes:
                    g.nesting.add((p, i))
    for e in all_edges:
        if e["metaclass"] == "Deployment":
            owner_el = e["el"].getparent()
            owner = xattr(owner_el, "id") if owner_el is not None else None
            for a in refs(e["el"], "deployedArtifact"):
                if owner in g.nodes and a in g.nodes:
                    g.nesting.add((owner, a))


def _is_attribute(el):
    """An owned attribute of a classifier that is not the end of an association."""
    parent = el.getparent()
    if parent is None or metaclass(parent) not in ("Class", "Interface", "DataType", "Component", "AssociationClass",
                                                    "Enumeration", "PrimitiveType", "Signal"):
        return False
    return not refs(el, "association")


def _guard_text(el):
    g = el.find("guard")
    if g is None:
        return ""
    v = g.get("value")
    if v is None:
        b = g.find("body")
        v = b.text if b is not None else (g.get("body") or g.get("name") or "")
    return clean(v)


def _notation_view_type(v):
    return xattr(v, "type") or ""


def diagrams(notation_path):
    """[(xmi:id, name, type)] of the diagrams in a Papyrus .notation file."""
    root = parse(notation_path).getroot()
    return [(xattr(d, "id"), d.get("name"), d.get("type")) for d in elements(root) if local(d) == "Diagram"]


class _Models:
    """The .uml files a .notation file points into, loaded on demand (same folder only)."""

    def __init__(self, base):
        self.base, self.roots, self.by_id = Path(base), {}, {}

    def load(self, f):
        if f and f not in self.roots:
            p = self.base / f
            local_file = not f.startswith(("pathmap:", "platform:", "http")) and p.exists()
            self.roots[f] = parse(p).getroot() if local_file else None
            if self.roots[f] is not None:
                for k, v in index([self.roots[f]]).items():
                    self.by_id.setdefault(k, v)

    def get(self, href):
        if not href or "#" not in href:
            return None
        f, frag = href.split("#", 1)
        self.load(f)
        return self.by_id.get(frag)


def read_papyrus_all(notation_path):
    """{diagram xmi:id: Graph} for every diagram of a Papyrus .notation file."""
    nroot = parse(notation_path).getroot()
    models = _Models(Path(notation_path).parent)
    models.load(Path(notation_path).with_suffix(".uml").name)  # the model with the same name first
    shapes, connectors = load_drawn()
    out = {}
    for d in (e for e in elements(nroot) if local(e) == "Diagram"):
        g = Graph("uml")
        rels = {}
        for v in d.iter():
            if not isinstance(v.tag, str):
                continue
            vt = _notation_view_type(v)
            if vt not in ("notation:Shape", "notation:Node", "notation:Connector", "notation:Edge"):
                continue
            e = v.find("element")
            el = models.get(e.get("href")) if e is not None else None
            if el is None:
                continue
            mc, i = metaclass(el), xattr(el, "id")
            if vt in ("notation:Shape", "notation:Node"):
                if mc in shapes and i not in g.nodes:
                    g.nodes[i] = {"type": node_type(el, mc), "label": _label(el), "bounds": None}
            elif mc in connectors:
                rels[i] = el
            elif mc not in EDGE_METACLASSES:
                g.notes.append(f"connector shows a {mc} ({i}), which is not a relationship; skipped")
        for i, el in rels.items():
            mc = metaclass(el)
            t, s, tg = edge(el, mc, models.by_id)
            g.edges.append({"id": i, "type": t, "source": s, "target": tg, "label": _label(el)})
            for end in (s, tg):
                if end not in g.nodes:
                    g.notes.append(f"{mc} {i}: end {end} is not shown in the diagram")
        _nest(g, models.by_id)
        g.extra.update(by_id=models.by_id, all_edges=_all_edges(models.by_id), diagram=d.get("name"),
                       diagram_type=d.get("type"))
        out[xattr(d, "id")] = g
    return out


def read_papyrus(notation_path, diagram):
    graphs = read_papyrus_all(notation_path)
    if diagram not in graphs:
        raise KeyError(f"diagram {diagram} is not in {notation_path}")
    return graphs[diagram]


# ---------------------------------------------------------------- rules from UML.xmi
_META = None


def metamodel():
    """From UML.xmi: constraint texts {id: (description, OCL)}, metaclass ancestors, property lower bounds."""
    global _META
    if _META is None:
        r = etree.parse(str(UML_XMI)).getroot()
        x = lambda el, a: xattr(el, a)  # noqa: E731
        constraints, parents, lower = {}, defaultdict(set), {}
        for cls in r.iter("packagedElement"):
            if x(cls, "type") != "uml:Class":
                continue
            name = cls.get("name")
            for gen in cls.findall("generalization"):
                parents[name].add(gen.get("general"))
            for rule in cls.findall("ownedRule"):
                c, s = rule.find("ownedComment"), rule.find("specification/body")
                constraints[x(rule, "id")] = (c.get("body") if c is not None else "",
                                             " ".join(s.text.split()) if s is not None and s.text else "")
            for a in cls.findall("ownedAttribute"):
                lv = a.find("lowerValue")
                lower[(name, a.get("name"))] = int(lv.get("value") or 0) if lv is not None else 1
        ancestors = {}

        def anc(c):
            if c not in ancestors:
                ancestors[c] = set()
                for p in parents.get(c, ()):
                    ancestors[c] |= {p} | anc(p)
            return ancestors[c]
        for c in list(parents):
            anc(c)
        _META = (constraints, ancestors, lower)
    return _META


def kind_of(mc, cls):
    _, ancestors, _ = metamodel()
    return mc == cls or cls in ancestors.get(mc, set())


def _c(rule_id, element, ok, detail="", note=""):
    constraints, _, _ = metamodel()
    text, ocl = constraints.get(rule_id, ("", ""))
    src = f"{SPEC} constraint {rule_id}: \"{text.strip()}\" OCL: {ocl}" + (f" ({note})" if note else "")
    return check(rule_id, src, element, ok, detail)


REQUIRED = [("Transition", "source"), ("Transition", "target"), ("ActivityEdge", "source"), ("ActivityEdge", "target"),
            ("Generalization", "general"), ("Include", "addition"), ("Extend", "extendedCase"),
            ("Dependency", "client"), ("Dependency", "supplier"), ("Association", "memberEnd")]


def rules(g):
    """OCL constraints of UML.xmi checked on every element they apply to, plus required references (lower bounds
    from UML.xmi) that must be present and resolve inside the file or to an external href."""
    constraints, _, lower = metamodel()
    by_id, all_edges = g.extra["by_id"], g.extra["all_edges"]
    inc, out = defaultdict(list), defaultdict(list)
    for e in all_edges:
        if e["metaclass"] in ("Transition", "ControlFlow", "ObjectFlow"):
            out[e["source"]].append(e)
            inc[e["target"]].append(e)
    assoc_of = defaultdict(list)  # classifier id -> associations with an end typed by it
    for e in all_edges:
        if e["metaclass"] in ASSOCIATIONS:
            ends = refs(e["el"], "memberEnd")
            types = [_first(by_id.get(m), "type") for m in ends]
            for t in set(types):
                if t:
                    assoc_of[t].append((ends, types))
    includes = defaultdict(set)
    parents = defaultdict(set)
    for e in all_edges:
        if e["metaclass"] == "Include":
            includes[e["source"]].add(e["target"])
        if e["metaclass"] == "Generalization":
            parents[e["source"]].add(e["target"])

    def closure(start, graph):
        seen, stack = set(), list(graph.get(start, ()))
        while stack:
            n = stack.pop()
            if n not in seen:
                seen.add(n)
                stack.extend(graph.get(n, ()))
        return seen

    checks = []
    for i, el in by_id.items():
        mc = metaclass(el)
        n_in, n_out = len(inc[i]), len(out[i])
        if mc == "Pseudostate":
            k = el.get("kind") or "initial"
            if k == "initial":
                checks.append(_c("Pseudostate-initial_vertex", i, n_out <= 1, f"{n_out} outgoing"))
            elif k == "join":
                checks.append(_c("Pseudostate-join_vertex", i, n_out == 1 and n_in >= 2, f"{n_in} in, {n_out} out"))
            elif k == "fork":
                checks.append(_c("Pseudostate-fork_vertex", i, n_in == 1 and n_out >= 2, f"{n_in} in, {n_out} out"))
            elif k == "junction":
                checks.append(_c("Pseudostate-junction_vertex", i, n_in >= 1 and n_out >= 1, f"{n_in} in, {n_out} out"))
            elif k == "choice":
                checks.append(_c("Pseudostate-choice_vertex", i, n_in >= 1 and n_out >= 1, f"{n_in} in, {n_out} out"))
            elif k in ("deepHistory", "shallowHistory"):
                checks.append(_c("Pseudostate-history_vertices", i, n_out <= 1, f"{n_out} outgoing"))
        elif mc == "Region":
            n_init = sum(1 for v in el.findall("subvertex") if metaclass(v) == "Pseudostate"
                         and (v.get("kind") or "initial") == "initial")
            checks.append(_c("Region-initial_vertex", i, n_init <= 1, f"{n_init} initial"))
        elif mc == "FinalState":
            checks.append(_c("FinalState-no_outgoing_transitions", i, n_out == 0, f"{n_out} outgoing"))
        elif mc == "Transition":
            src, tgt = by_id.get(_first(el, "source")), by_id.get(_first(el, "target"))
            has_trigger, has_guard = bool(el.findall("trigger")), bool(refs(el, "guard"))
            if src is not None and metaclass(src) == "Pseudostate":
                sk = src.get("kind") or "initial"
                if sk == "fork":
                    checks.append(_c("Transition-fork_segment_guards", i, not has_guard and not has_trigger))
                if sk != "initial":
                    checks.append(_c("Transition-outgoing_pseudostates", i, not has_trigger))
            if tgt is not None and metaclass(tgt) == "Pseudostate" and tgt.get("kind") == "join":
                checks.append(_c("Transition-join_segment_guards", i, not has_guard and not has_trigger))
        elif mc == "InitialNode":
            checks.append(_c("InitialNode-no_incoming_edges", i, n_in == 0, f"{n_in} incoming"))
            checks.append(_c("InitialNode-control_edges", i, all(e["metaclass"] == "ControlFlow" for e in out[i])))
        elif mc and kind_of(mc, "FinalNode"):
            checks.append(_c("FinalNode-no_outgoing_edges", i, n_out == 0, f"{n_out} outgoing"))
        elif mc == "DecisionNode":
            checks.append(_c("DecisionNode-incoming_outgoing_edges", i, n_in in (1, 2) and n_out > 0,
                             f"{n_in} in, {n_out} out"))
        elif mc == "MergeNode":
            checks.append(_c("MergeNode-one_outgoing_edge", i, n_out == 1, f"{n_out} outgoing"))
            kinds = {e["metaclass"] for e in inc[i] + out[i]}
            checks.append(_c("MergeNode-edges", i, len(kinds) <= 1, ", ".join(sorted(kinds))))
        elif mc == "ForkNode":
            checks.append(_c("ForkNode-one_incoming_edge", i, n_in == 1, f"{n_in} incoming"))
        elif mc == "JoinNode":
            checks.append(_c("JoinNode-one_outgoing_edge", i, n_out == 1, f"{n_out} outgoing"))
        if mc == "UseCase":
            checks.append(_c("UseCase-must_have_name", i, bool(clean(el.get("name")))))
            checks.append(_c("UseCase-binary_associations", i, all(len(ends) == 2 for ends, _ in assoc_of[i])))
            checks.append(_c("UseCase-cannot_include_self", i, i not in closure(i, includes)))
        if mc == "Actor":
            checks.append(_c("Actor-must_have_name", i, bool(clean(el.get("name")))))
            ok = True
            for ends, types in assoc_of[i]:
                others = [by_id.get(t) for t in types if t != i] or [el]
                other_mcs = [metaclass(o) if o is not None else None for o in others]
                ok &= len(ends) == 2 and all(m is not None and (kind_of(m, "UseCase") or (kind_of(m, "Class") and not
                                                                                      kind_of(m, "Behavior")))
                                             for m in other_mcs)
            checks.append(_c("Actor-associations", i, ok, note="checked on the type of the other end, as the "
                                                               "constraint's description states"))
        if mc and kind_of(mc, "Classifier") and parents.get(i):
            checks.append(_c("Classifier-no_cycles_in_generalization", i, i not in closure(i, parents)))
        if mc in ASSOCIATIONS:
            ends = [by_id.get(m) for m in refs(el, "memberEnd")]
            aggs = [e.get("aggregation") or "none" for e in ends if e is not None]
            ok = not any(a != "none" for a in aggs) or (len(ends) == 2 and "none" in aggs)
            checks.append(_c("Association-binary_associations", i, ok, ", ".join(aggs)))
        for cls, prop in REQUIRED:
            if mc and kind_of(mc, cls):
                rs = refs(el, prop)
                need = lower.get((cls, prop), 1)
                unresolved = [r for r in rs if r not in by_id and not _is_href(el, prop, r)]
                checks.append(check(f"{cls}::{prop} required", f"{SPEC}: {cls}::{prop} has lower bound {need}; the "
                                                                f"reference must point at an element", i,
                                    len(rs) >= need and not unresolved,
                                    f"{len(rs)} given" + (f", unresolved {unresolved}" if unresolved else "")))
    return checks


def _is_href(el, prop, r):
    return any((c.get("href") or "").endswith("#" + r) for c in el.findall(prop))


def build_drawn(notation_files):
    """For each metaclass and each model (the .uml next to a .notation file): the share of that model's elements of the
    metaclass that its diagrams draw (as shapes; relationships as connectors). Each model is one vote: a metaclass
    counts as a diagram element when the median share over the models containing it is at least one half."""
    import statistics
    per_s, per_c, n = defaultdict(list), defaultdict(list), 0
    for f in notation_files:
        model = Path(f).with_suffix(".uml")
        if not model.exists():
            continue
        try:
            root, mroot = parse(f).getroot(), parse(model).getroot()
        except etree.XMLSyntaxError:
            continue
        n += 1
        ids, inst = {}, defaultdict(int)
        for el in elements(mroot):
            mc, i = metaclass(el), xattr(el, "id")
            if mc and i:
                ids[i] = mc
                inst[mc] += 1
        seen_s, seen_c = set(), set()
        for v in root.iter():
            if not isinstance(v.tag, str):
                continue
            vt = _notation_view_type(v)
            e = v.find("element")
            if e is None or vt not in ("notation:Shape", "notation:Node", "notation:Connector", "notation:Edge"):
                continue
            href = e.get("href") or ""
            if href.startswith(model.name + "#") and href.split("#", 1)[1] in ids:
                (seen_s if vt in ("notation:Shape", "notation:Node") else seen_c).add(href.split("#", 1)[1])
        drawn_s, drawn_c = defaultdict(int), defaultdict(int)
        for i in seen_s:
            drawn_s[ids[i]] += 1
        for i in seen_c:
            drawn_c[ids[i]] += 1
        for mc, k in inst.items():
            if mc in EDGE_METACLASSES:
                per_c[mc].append(drawn_c[mc] / k)
            else:
                per_s[mc].append(drawn_s[mc] / k)

    def table(per):
        rows = {mc: {"models": len(v), "median_share": round(statistics.median(v), 3)} for mc, v in per.items()
                if any(v)}
        return dict(sorted(rows.items(), key=lambda kv: -kv[1]["models"]))
    ts, tc = table(per_s), table(per_c)
    return {"files": n, "shapes": [mc for mc, v in ts.items() if v["median_share"] >= 0.5],
            "connectors": [mc for mc, v in tc.items() if v["median_share"] >= 0.5],
            "counts_shapes": ts, "counts_connectors": tc}
