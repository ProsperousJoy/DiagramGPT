"""Intermediate graph format (what the LLM writes) and conversions.

Intermediate format (one per diagram, one language):
    {"nodes": [{"id", "type", "label", "parent"}],
     "edges": [{"type", "source", "target", "label"}]}
- edge ids are assigned by code; uml_sequence message order = position in `edges`.
- `type` values come from schema/vocab.yaml for the diagram type.

Functions:
    json_schema(diagram_type)          -> JSON Schema (for Ollama `format=` constrained decoding)
    validate(inter, diagram_type)      -> list of error strings (structure only)
    to_key(inter, diagram_type)        -> key.json-shaped dict (for check_notation / scoring)
    from_key(key, lang="en")           -> intermediate dict (for few-shot from data/dev and tests)
"""
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
VOCAB = yaml.safe_load((ROOT / "schema" / "vocab.yaml").read_text(encoding="utf-8"))


def json_schema(diagram_type):
    v = VOCAB[diagram_type]
    return {
        "type": "object",
        "properties": {
            "nodes": {"type": "array", "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "type": {"type": "string", "enum": list(v["nodes"])},
                    "label": {"type": "string"},
                    "parent": {"type": ["string", "null"]},
                },
                "required": ["id", "type", "label", "parent"],
            }},
            "edges": {"type": "array", "items": {
                "type": "object",
                "properties": {
                    "type": {"type": "string", "enum": list(v["edges"])},
                    "source": {"type": "string"},
                    "target": {"type": "string"},
                    "label": {"type": "string"},
                },
                "required": ["type", "source", "target", "label"],
            }},
        },
        "required": ["nodes", "edges"],
    }


def validate(inter, diagram_type):
    """Structural checks the JSON Schema cannot express. Empty list = OK."""
    errs = []
    if not isinstance(inter, dict):
        return ["top level must be an object with 'nodes' and 'edges'"]
    v = VOCAB[diagram_type]
    nodes, edges = inter.get("nodes"), inter.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        return ["'nodes' and 'edges' must both be lists"]
    if not nodes:
        errs.append("no nodes")
    ids = {}
    for i, n in enumerate(nodes):
        if not isinstance(n, dict):
            errs.append(f"nodes[{i}] is not an object")
            continue
        nid = n.get("id")
        if not isinstance(nid, str) or not nid.strip():
            errs.append(f"nodes[{i}] has no id")
            continue
        if nid in ids:
            errs.append(f"duplicate node id '{nid}'")
        ids[nid] = n
        if n.get("type") not in v["nodes"]:
            errs.append(f"node '{nid}': type '{n.get('type')}' is not allowed for {diagram_type}")
    for nid, n in ids.items():
        p = n.get("parent")
        if p is None:
            continue
        if p not in ids:
            errs.append(f"node '{nid}': parent '{p}' does not exist")
            continue
        seen, cur = {nid}, p
        while cur is not None and cur in ids:
            if cur in seen:
                errs.append(f"node '{nid}': parent chain forms a cycle")
                break
            seen.add(cur)
            cur = ids[cur].get("parent")
    for i, e in enumerate(edges):
        if not isinstance(e, dict):
            errs.append(f"edges[{i}] is not an object")
            continue
        if e.get("type") not in v["edges"]:
            errs.append(f"edges[{i}]: type '{e.get('type')}' is not allowed for {diagram_type}")
        for end in ("source", "target"):
            if e.get(end) not in ids:
                errs.append(f"edges[{i}] ({e.get('type')}): {end} '{e.get(end)}' is not a node id")
    return errs


def to_key(inter, diagram_type):
    seq = diagram_type == "uml_sequence"
    nodes = [{"id": n["id"], "type": n["type"], "label": n.get("label") or "",
              "parent": n.get("parent")} for n in inter["nodes"]]
    edges = [{"id": f"e{i}", "type": e["type"], "source": e["source"], "target": e["target"],
              "label": e.get("label") or "", "order": i if seq else None}
             for i, e in enumerate(inter["edges"], 1)]
    return {"diagram_type": diagram_type, "nodes": nodes, "edges": edges}


def from_key(key, lang="en"):
    f = "label" if lang == "en" else "label_id"
    edges = list(key["edges"])
    if key.get("diagram_type") == "uml_sequence":
        edges.sort(key=lambda e: e["order"])
    return {
        "nodes": [{"id": n["id"], "type": n["type"], "label": n.get(f) or "",
                   "parent": n.get("parent")} for n in key["nodes"]],
        "edges": [{"type": e["type"], "source": e["source"], "target": e["target"],
                   "label": e.get(f) or ""} for e in edges],
    }
