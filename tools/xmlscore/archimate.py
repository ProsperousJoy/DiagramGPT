"""ArchiMate Model Exchange File Format (The Open Group) read as written, one view at a time, and the ArchiMate 3.2
relationship table as implemented in Archi.

Reading. Identifiers, xsi:type values and attribute names are the file's own.
- Nodes are the nodes of the view. A node that shows a model element (elementRef) is that element:
  type = the element's xsi:type, label = its name. A diagram-only node (xsi:type "Container" or "Label" in the 3.x
  format, type="group" in 2.1) is the node itself, with its <label>.
- Edges are the view's connections. A connection that shows a relationship (relationshipRef) is that relationship:
  type = its xsi:type, ends = its source and target in the model, label = its name. Access adds its accessType
  (default "Access", archimate3_Model.xsd) and Association adds isDirected="true" when set: both change the symbol.
  A diagram-only connection (xsi:type "Line") uses its own two nodes as ends.
- Nesting: a node drawn inside another node.
- Bounds: the node's x, y, w, h.

Rule: every relationship in the file must be allowed between its source and target concepts by Archi's
relationships.xml (version="3.2", MIT licence, Copyright Phillip Beauvoir, Jean-Baptiste Sarrodie, The Open Group;
schema/rules/archimate/). Exchange-format names are turned into Archi's names with Archi's own XMLTypeMapper.java
(e.g. "Access" -> AccessRelationship, "AndJunction"/"OrJunction" -> Junction). The ArchiMate 3.2 specification's
Appendix B could not be read here (it needs an Open Group login), so the table is Archi's, not checked against it.
"""
import re

from lxml import etree

from .common import RULES, XSI, Graph, check, clean, parse

NS3 = "http://www.opengroup.org/xsd/archimate/3.0/"
NS21 = "http://www.opengroup.org/xsd/archimate"


def _name(el, nsu):
    for tag in ("name", "label"):
        n = el.find(f"{{{nsu}}}{tag}")
        if n is not None:
            return clean(n.text)
    return ""


def _type(el):
    return el.get(f"{{{XSI}}}type")


def _model(root, nsu):
    elems = {e.get("identifier"): {"type": _type(e), "label": _name(e, nsu)} for e in root.iter(f"{{{nsu}}}element")}
    rels = {}
    for r in root.iter(f"{{{nsu}}}relationship"):
        t = _type(r) or "?"
        key = t
        if t == "Access":
            key += "|accessType=" + (r.get("accessType") or "Access")
        if t == "Association" and r.get("isDirected") == "true":
            key += "|isDirected=true"
        rels[r.get("identifier")] = {"type": key, "base": t, "source": r.get("source"), "target": r.get("target"),
                                     "label": _name(r, nsu)}
    return elems, rels


def views(path):
    """[(identifier, name, viewpoint)] of every view in the file."""
    root = parse(path).getroot()
    nsu = etree.QName(root).namespace
    return [(v.get("identifier"), _name(v, nsu), v.get("viewpoint")) for v in root.iter(f"{{{nsu}}}view")]


def _graph(root, nsu, elems, rels, vs):
    g = Graph("archimate")
    node_key = {}

    def walk(node, parent_key):
        nid = node.get("identifier")
        eref = node.get("elementRef") or node.get("elementref")
        if eref:
            key = eref
            info = elems.get(eref)
            if info is None:
                g.notes.append(f"node {nid}: elementRef {eref} is not in the file")
                typ, lab = "?", ""
            else:
                typ, lab = info["type"], info["label"]
        else:
            key = nid
            typ, lab = _type(node) or node.get("type") or "?", _name(node, nsu)
        node_key[nid] = key
        try:
            b = [float(node.get(k)) for k in ("x", "y", "w", "h")]
        except (TypeError, ValueError):
            b = None
        if key not in g.nodes:
            g.nodes[key] = {"type": typ, "label": lab, "bounds": b}
        if parent_key is not None and parent_key != key:
            g.nesting.add((parent_key, key))
        for c in node.findall(f"{{{nsu}}}node"):
            walk(c, key)

    for v in vs:
        for n in v.findall(f"{{{nsu}}}node"):
            walk(n, None)
    # a connection may start or end on another connection: its end is then that connection's relationship (or itself)
    for v in vs:
        for c in v.iter(f"{{{nsu}}}connection"):
            node_key.setdefault(c.get("identifier"), c.get("relationshipRef") or c.get("relationshipref")
                                or c.get("identifier"))
    seen = set()
    for v in vs:
        for c in v.iter(f"{{{nsu}}}connection"):
            rref = c.get("relationshipRef") or c.get("relationshipref")
            if rref:
                r = rels.get(rref)
                if r is None:
                    g.notes.append(f"connection {c.get('identifier')}: relationshipRef {rref} is not in the file")
                    continue
                if rref in seen:
                    continue
                seen.add(rref)
                g.edges.append({"id": rref, "type": r["type"], "source": r["source"], "target": r["target"],
                                "label": r["label"]})
            else:
                g.edges.append({"id": c.get("identifier"), "type": _type(c) or "Line",
                                "source": node_key.get(c.get("source")), "target": node_key.get(c.get("target")),
                                "label": _name(c, nsu)})
    edge_ids = {e["id"] for e in g.edges}
    for e in g.edges:
        for end in (e["source"], e["target"]):
            if end not in g.nodes and end not in edge_ids:
                g.notes.append(f"{e['type']} {e['id']}: end {end} is not shown in the view")
    g.extra.update(elements=elems, relationships=rels, namespace=nsu, views=[v.get("identifier") for v in vs])
    return g


def read(path, view=None):
    """One view (by identifier) or, with view=None, everything drawn in all views of the file."""
    root = parse(path).getroot()
    nsu = etree.QName(root).namespace
    elems, rels = _model(root, nsu)
    vs = list(root.iter(f"{{{nsu}}}view"))
    if view is not None:
        vs = [v for v in vs if v.get("identifier") == view]
        if not vs:
            raise KeyError(f"view {view} is not in {path}")
    return _graph(root, nsu, elems, rels, vs)


def read_views(path):
    """{view identifier: Graph} for every view, parsing the file once."""
    root = parse(path).getroot()
    nsu = etree.QName(root).namespace
    elems, rels = _model(root, nsu)
    return {v.get("identifier"): _graph(root, nsu, elems, rels, [v]) for v in root.iter(f"{{{nsu}}}view")}


_TABLE = None


def archi_table():
    """(allowed[(source concept, target concept)] -> set of Archi relationship names, exchange name -> Archi name)."""
    global _TABLE
    if _TABLE is None:
        d = RULES / "archimate"
        keys = {k.get("char"): k.get("relationship") for k in etree.parse(str(d / "relationships-keys.xml")).getroot().iter("key")}
        allowed = {}
        for s in etree.parse(str(d / "relationships.xml")).getroot().iter("source"):
            for t in s.iter("target"):
                allowed[(s.get("concept"), t.get("concept"))] = {keys[c] for c in (t.get("relations") or "") if c in keys}
        mapper = dict(re.findall(r'ElementsMapping\.put\("(\w+)",\s*IArchimatePackage\.eINSTANCE\.get(\w+)\(\)\)',
                                 (d / "XMLTypeMapper.java").read_text()))
        _TABLE = (allowed, mapper)
    return _TABLE


SOURCE = ("Archi relationships.xml version=\"3.2\" (ArchiMate 3.2 relationship table as implemented in Archi, MIT; "
          "schema/rules/archimate/relationships.xml)")


def rules(g):
    allowed, mapper = archi_table()
    elems, rels = g.extra["elements"], g.extra["relationships"]
    checks = []
    for rid, r in rels.items():
        def concept(end):
            if end in elems:
                return mapper.get(elems[end]["type"])
            if end in rels:
                return "Relationship"
            return None
        s, t, rel = concept(r["source"]), concept(r["target"]), mapper.get(r["base"])
        ok = s is not None and t is not None and rel is not None and rel in allowed.get((s, t), set())
        checks.append(check("relationship_allowed", SOURCE, rid, ok,
                            f"{s or r['source']} -{r['base']}-> {t or r['target']}"))
    return checks
