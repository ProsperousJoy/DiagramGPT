"""Test helper: write a UML XMI file that states exactly what a Graph (from the PlantUML reader) states, in the way
UML 2.5.1 XMI normally states it. Scoring that file against the PlantUML reference must give match = 1.0; if it does
not, the PlantUML reader and the XMI reader disagree about what the same diagram contains."""
from xml.sax.saxutils import quoteattr

XMI = "http://www.omg.org/spec/XMI/20131001"
UML = "http://www.eclipse.org/uml2/5.0.0/UML"

NODE_TAG = {"Property": "ownedAttribute", "EnumerationLiteral": "ownedLiteral", "Lifeline": "lifeline",
            "OpaqueAction": "node", "InitialNode": "node", "ActivityFinalNode": "node", "FlowFinalNode": "node",
            "DecisionNode": "node", "MergeNode": "node", "ForkNode": "node", "JoinNode": "node",
            "ActivityPartition": "group"}


def _a(**kw):
    return "".join(f" {k.replace('_', ':', 1) if k.startswith('xmi_') else k}={quoteattr(str(v))}"
                   for k, v in kw.items() if v not in (None, ""))


def write(g, path):
    parent_of = {c: p for p, c in g.nesting}
    children = {}
    for c, p in parent_of.items():
        children.setdefault(p, []).append(c)
    assoc_class_ids = {e["id"] for e in g.edges if e["type"] == "AssociationClass"}
    owned = {}  # node id -> extra child XML owned by that node (generalizations, includes, ...)
    top = []  # packaged relationships
    fragments = []
    for e in g.edges:
        t, _, opt = e["type"].partition("|")
        s, d, lab = e["source"], e["target"], e["label"]
        if t == "Generalization":
            owned.setdefault(s, []).append(f'<generalization{_a(xmi_type="uml:Generalization", xmi_id=e["id"], general=d)}/>')
        elif t == "InterfaceRealization":
            owned.setdefault(s, []).append(f'<interfaceRealization{_a(xmi_type="uml:InterfaceRealization", xmi_id=e["id"], client=s, contract=d)}/>')
        elif t == "Include":
            owned.setdefault(s, []).append(f'<include{_a(xmi_type="uml:Include", xmi_id=e["id"], addition=d)}/>')
        elif t == "Extend":
            owned.setdefault(s, []).append(f'<extend{_a(xmi_type="uml:Extend", xmi_id=e["id"], extendedCase=d)}/>')
        elif t in ("Dependency", "Usage"):
            top.append(f'<packagedElement{_a(xmi_type="uml:" + t, xmi_id=e["id"], name=lab, client=s, supplier=d)}/>')
        elif t in ("Association", "AssociationClass", "CommunicationPath"):
            agg = opt.split("=", 1)[1] if opt.startswith("aggregation=") else None
            e1, e2 = e["id"] + "_e1", e["id"] + "_e2"
            ends = (f'<ownedEnd{_a(xmi_type="uml:Property", xmi_id=e1, type=s, association=e["id"], aggregation=agg)}/>'
                    f'<ownedEnd{_a(xmi_type="uml:Property", xmi_id=e2, type=d, association=e["id"])}/>')
            inner = ""
            if t == "AssociationClass":
                inner = "".join(_node_xml(g, c, children, owned, assoc_class_ids) for c in children.get(e["id"], []))
            top.append(f'<packagedElement{_a(xmi_type="uml:" + t, xmi_id=e["id"], name=lab, memberEnd=f"{e1} {e2}")}>'
                       f'{ends}{inner}</packagedElement>')
        elif t == "Message":
            sort = opt.split("=", 1)[1]
            o1, o2 = e["id"] + "_send", e["id"] + "_recv"
            fragments.append(f'<fragment{_a(xmi_type="uml:MessageOccurrenceSpecification", xmi_id=o1, covered=s, message=e["id"])}/>')
            fragments.append(f'<fragment{_a(xmi_type="uml:MessageOccurrenceSpecification", xmi_id=o2, covered=d, message=e["id"])}/>')
            top.append(("message", f'<message{_a(xmi_type="uml:Message", xmi_id=e["id"], name=lab, messageSort=sort, sendEvent=o1, receiveEvent=o2)}/>'))
        elif t == "ControlFlow":
            top.append(("edge", f'<edge{_a(xmi_type="uml:ControlFlow", xmi_id=e["id"], name=lab, source=s, target=d)}/>'))
        else:
            raise ValueError(f"no XMI form for edge type {e['type']}")
    roots = [i for i in g.nodes if i not in parent_of and i not in assoc_class_ids]
    kinds = {g.nodes[i]["type"] for i in g.nodes}
    plain = [x for x in top if isinstance(x, str)]
    if kinds & {"Lifeline"}:
        body = "".join(_node_xml(g, i, children, owned, assoc_class_ids) for i in roots)
        body += "".join(fragments) + "".join(x[1] for x in top if not isinstance(x, str))
        content = f'<packagedElement xmi:type="uml:Interaction" xmi:id="interaction" name="I">{body}</packagedElement>'
    elif kinds & set(NODE_TAG) - {"Property", "EnumerationLiteral", "Lifeline"}:
        # activity: partitions hold their actions by reference (ActivityPartition.node), as XMI does
        acts, groups = [], []
        for i in g.nodes:
            if i in assoc_class_ids:
                continue
            n = g.nodes[i]
            if n["type"] == "ActivityPartition":
                members = " ".join(children.get(i, []))
                groups.append(f'<group{_a(xmi_type="uml:ActivityPartition", xmi_id=i, name=n["label"], node=members)}/>')
            else:
                acts.append(f'<node{_a(xmi_type="uml:" + n["type"], xmi_id=i, name=n["label"])}/>')
        edges = "".join(x[1] for x in top if not isinstance(x, str))
        content = f'<packagedElement xmi:type="uml:Activity" xmi:id="activity" name="A">{"".join(groups)}{"".join(acts)}{edges}</packagedElement>'
    else:
        content = "".join(_node_xml(g, i, children, owned, assoc_class_ids) for i in roots)
    content += "".join(plain)
    xml = (f'<?xml version="1.0" encoding="UTF-8"?>\n<uml:Model xmi:version="20131001" xmlns:xmi="{XMI}" '
           f'xmlns:uml="{UML}" xmi:id="model" name="M">{content}</uml:Model>\n')
    with open(path, "w", encoding="utf-8") as f:
        f.write(xml)


def _node_xml(g, i, children, owned, assoc_class_ids):
    n = g.nodes[i]
    if n["type"] == "Subject":  # a use case subject is a classifier owning its use cases
        n = dict(n, type="Component")
    tag = NODE_TAG.get(n["type"], "packagedElement")
    inner = "".join(owned.get(i, []))
    inner += "".join(_node_xml(g, c, children, owned, assoc_class_ids) for c in children.get(i, [])
                     if c not in assoc_class_ids)
    return f'<{tag}{_a(xmi_type="uml:" + n["type"], xmi_id=i, name=n["label"])}>{inner}</{tag}>'
