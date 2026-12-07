#!/usr/bin/env python3
"""Convert one view of the ArchiSurance ArchiMate exchange file into an answer key (key.json).

The model is an ArchiMate 2.1 Model Exchange File (namespace http://www.opengroup.org/xsd/archimate).

Usage:
  python3 convert.py MODEL.xml --list                 # list views with element/relationship counts
  python3 convert.py MODEL.xml VIEW_ID OUT_KEY.json   # write key.json for one view

Mapping:
  * every element drawn in the view (a <node elementref=...>) -> node; type mapped to schema/vocab.yaml
  * parent = nearest enclosing *model element* drawn in the view; diagram-only group boxes
    (<node> without elementref) are not model elements and are skipped, their children get parent null
  * every relationship drawn in the view (a <connection relationshipref=...>) -> edge; source/target as
    in the model (the 2.1 UsedBy relationship is mapped to Serving: source = served service, target = user)
  * node ids and edge ids are the exchange-file identifiers
  * same type+label twice in one key: the second gets the label suffix " (2)", the third " (3)", ...
"""
import argparse
import json
import sys
from pathlib import Path

from lxml import etree

XSI_TYPE = "{http://www.w3.org/2001/XMLSchema-instance}type"
NS = {"a": "http://www.opengroup.org/xsd/archimate"}

# exchange-file (ArchiMate 2.1) element type -> vocab name
ELEMENT_MAP = {
    "BusinessActor": "BusinessActor", "BusinessRole": "BusinessRole",
    "BusinessCollaboration": "BusinessCollaboration", "BusinessInterface": "BusinessInterface",
    "BusinessProcess": "BusinessProcess", "BusinessFunction": "BusinessFunction",
    "BusinessInteraction": "BusinessInteraction", "BusinessEvent": "BusinessEvent",
    "BusinessService": "BusinessService", "BusinessObject": "BusinessObject",
    "Contract": "Contract", "Representation": "Representation", "Product": "Product",
    "ApplicationComponent": "ApplicationComponent", "ApplicationCollaboration": "ApplicationCollaboration",
    "ApplicationInterface": "ApplicationInterface", "ApplicationFunction": "ApplicationFunction",
    "ApplicationInteraction": "ApplicationInteraction", "ApplicationProcess": "ApplicationProcess",
    "ApplicationEvent": "ApplicationEvent", "ApplicationService": "ApplicationService",
    "DataObject": "DataObject",
    "Node": "Node", "Device": "Device", "SystemSoftware": "SystemSoftware",
    "TechnologyCollaboration": "TechnologyCollaboration", "TechnologyInterface": "TechnologyInterface",
    "Path": "Path", "Network": "CommunicationNetwork", "CommunicationNetwork": "CommunicationNetwork",
    "TechnologyFunction": "TechnologyFunction", "TechnologyProcess": "TechnologyProcess",
    "TechnologyInteraction": "TechnologyInteraction", "TechnologyEvent": "TechnologyEvent",
    "InfrastructureService": "TechnologyService", "TechnologyService": "TechnologyService",
    "Artifact": "Artifact",
    "Stakeholder": "Stakeholder", "Driver": "Driver", "Assessment": "Assessment", "Goal": "Goal",
    "Outcome": "Outcome", "Principle": "Principle", "Requirement": "Requirement",
    "Constraint": "Constraint", "Meaning": "Meaning", "Value": "Value", "Resource": "Resource",
    "Capability": "Capability", "ValueStream": "ValueStream", "CourseOfAction": "CourseOfAction",
    "Location": "Location", "Grouping": "Grouping", "Junction": "Junction",
    "AndJunction": "Junction", "OrJunction": "Junction",
}

# exchange-file relationship type -> vocab edge type
RELATIONSHIP_MAP = {
    "AccessRelationship": "Access", "AggregationRelationship": "Aggregation",
    "AssignmentRelationship": "Assignment", "AssociationRelationship": "Association",
    "CompositionRelationship": "Composition", "FlowRelationship": "Flow",
    "InfluenceRelationship": "Influence", "RealisationRelationship": "Realization",
    "RealizationRelationship": "Realization", "ServingRelationship": "Serving",
    "UsedByRelationship": "Serving", "SpecialisationRelationship": "Specialization",
    "SpecializationRelationship": "Specialization", "TriggeringRelationship": "Triggering",
}


def xtype(el):
    return (el.get(XSI_TYPE) or "").split(":")[-1]


def english(el):
    """Text of the first <name>/<label> child, preferring xml:lang="en"; inner whitespace collapsed."""
    for tag in ("name", "label"):
        kids = el.findall(f"a:{tag}", NS)
        for k in kids:
            if k.get("{http://www.w3.org/XML/1998/namespace}lang") == "en":
                return " ".join((k.text or "").split())
        if kids:
            return " ".join((kids[0].text or "").split())
    return ""


def load_model(path):
    root = etree.parse(str(path)).getroot()
    elements = {e.get("identifier"): e for e in root.findall("a:elements/a:element", NS)}
    relationships = {r.get("identifier"): r for r in root.findall("a:relationships/a:relationship", NS)}
    views = root.findall("a:views/a:diagrams/a:view", NS) or root.findall("a:views/a:view", NS)
    return elements, relationships, views


def list_views(path):
    elements, relationships, views = load_model(path)
    for v in views:
        drawn = v.findall(".//a:node[@elementref]", NS)
        conns = v.findall(".//a:connection[@relationshipref]", NS)
        print(f"{v.get('identifier')}\t{v.get('viewpoint') or '-'}\t{english(v)!r}\t"
              f"elements={len(drawn)}\trelationships={len(conns)}")


def convert(model_path, view_id):
    elements, relationships, views = load_model(model_path)
    view = next((v for v in views if v.get("identifier") == view_id), None)
    if view is None:
        raise SystemExit(f"view {view_id} not found")
    warnings = []

    nodes, node_ids_in_view = [], set()

    def walk(xml_node, parent_id):
        for child in xml_node.findall("a:node", NS):
            ref = child.get("elementref")
            if ref is None:  # diagram-only group / note: not a model element
                walk(child, parent_id)
                continue
            el = elements.get(ref)
            if el is None:
                raise SystemExit(f"elementref {ref} not in model")
            vtype = ELEMENT_MAP.get(xtype(el))
            if vtype is None:
                raise SystemExit(f"element type {xtype(el)} has no vocab mapping")
            if ref in node_ids_in_view:
                warnings.append(f"element {ref} drawn twice in view; kept first")
            else:
                node_ids_in_view.add(ref)
                nodes.append({"id": ref, "type": vtype, "label": english(el), "label_id": "",
                              "parent": parent_id, "_xml_type": xtype(el)})
            walk(child, ref)

    walk(view, None)

    # disambiguate duplicate type+label
    seen = {}
    for n in nodes:
        key = (n["type"], n["label"])
        seen[key] = seen.get(key, 0) + 1
        if seen[key] > 1:
            n["label"] = f"{n['label']} ({seen[key]})"
    for n in nodes:
        del n["_xml_type"]

    # parent must be a node in this view; otherwise fall back to null
    ids = {n["id"] for n in nodes}
    for n in nodes:
        if n["parent"] not in ids:
            n["parent"] = None

    edges, seen_edges = [], set()
    for conn in view.findall(".//a:connection[@relationshipref]", NS):
        rel = relationships.get(conn.get("relationshipref"))
        if rel is None:
            warnings.append(f"connection refers to missing relationship {conn.get('relationshipref')}")
            continue
        if rel.get("identifier") in seen_edges:
            continue
        seen_edges.add(rel.get("identifier"))
        etype = RELATIONSHIP_MAP.get(xtype(rel))
        if etype is None:
            raise SystemExit(f"relationship type {xtype(rel)} has no vocab mapping")
        src, tgt = rel.get("source"), rel.get("target")
        if src not in ids or tgt not in ids:
            warnings.append(f"relationship {rel.get('identifier')} has an endpoint outside the view; skipped")
            continue
        edges.append({"id": rel.get("identifier"), "type": etype, "source": src, "target": tgt,
                      "label": english(rel), "label_id": "", "order": None})

    key = {"diagram_type": "archimate", "nodes": nodes, "edges": edges}
    return key, warnings, english(view)


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("model")
    ap.add_argument("view", nargs="?")
    ap.add_argument("out", nargs="?")
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args(argv)
    if args.list:
        list_views(args.model)
        return 0
    if not (args.view and args.out):
        ap.error("VIEW_ID and OUT_KEY.json are required unless --list is given")
    key, warnings, view_name = convert(args.model, args.view)
    Path(args.out).write_text(json.dumps(key, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{args.view} ({view_name}): {len(key['nodes'])} nodes, {len(key['edges'])} edges -> {args.out}")
    for w in warnings:
        print("WARN", w, file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
