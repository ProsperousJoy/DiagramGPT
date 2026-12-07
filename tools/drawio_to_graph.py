#!/usr/bin/env python3
"""Convert an uncompressed draw.io file into the key.json graph format (spec section 1).

Usage: python3 tools/drawio_to_graph.py FILE.drawio [--type DIAGRAM_TYPE]
Function: to_graph(path, diagram_type=None) -> dict
Nodes = vertex cells with dgType; edges = edge cells with dgType. Cells without dgType are ignored.
"""
import html, json, re, sys
from pathlib import Path
from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_drawio import cells, style_dict  # noqa: E402

_BR = re.compile(r"<\s*(?:br|/p|/div|/li)\s*/?>", re.I)
_TAG = re.compile(r"<[^>]*>")


def clean_label(s):
    s = _BR.sub(" ", s or "")
    s = _TAG.sub("", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


NAME_ONLY_TYPES = {"class", "abstractClass", "interface", "enumeration"}


def first_line(s):
    """Class-like shapes often hold name + attributes in one label; keep only the name line."""
    s = _BR.sub("\n", s or "")
    s = _TAG.sub("\n", s)
    for line in html.unescape(s).splitlines():
        line = re.sub(r"\s+", " ", line).strip().strip("<>\u00ab\u00bb").strip()
        if line and not line.lower().startswith(("interface", "enumeration", "abstract")) or line and len(s) < 3:
            return line
    return clean_label(s)


def to_graph(path, diagram_type=None):
    root = etree.parse(str(path)).getroot()
    nodes, edges = [], []
    for d in root.iter("diagram"):
        cs = list(cells(d))
        typed_vertices = {i for i, c, _ in cs
                          if c.get("vertex") == "1" and style_dict(c.get("style")).get("dgType")}
        for cid, c, w in cs:
            st = style_dict(c.get("style"))
            t = st.get("dgType")
            if not t:
                continue
            raw = w.get("label") if w is not None and w.get("label") is not None else c.get("value")
            label = first_line(raw) if t in NAME_ONLY_TYPES else clean_label(raw)
            if c.get("vertex") == "1":
                p = c.get("parent")
                nodes.append({"id": cid, "type": t, "label": label,
                              "parent": p if p in typed_vertices else None})
            elif c.get("edge") == "1":
                o = st.get("dgOrder")
                try:
                    o = int(o) if o is not None else None
                except ValueError:
                    o = None
                edges.append({"id": cid, "type": t, "source": c.get("source"),
                              "target": c.get("target"), "label": label, "order": o})
    return {"diagram_type": diagram_type, "nodes": nodes, "edges": edges}


if __name__ == "__main__":
    args = sys.argv[1:]
    dt = None
    if "--type" in args:
        i = args.index("--type")
        dt = args[i + 1]
        del args[i:i + 2]
    print(json.dumps(to_graph(args[0], dt), indent=2, ensure_ascii=False))
