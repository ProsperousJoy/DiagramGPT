#!/usr/bin/env python3
"""Metric 6: layout score 0-100 from the geometry in a draw.io file (higher is neater).

Penalties (weights sum to 100):
  overlap   25  share of leaf nodes that overlap another leaf node (containers are exempt)
  through   20  share of edges whose straight path crosses a node that is not its source/target
  crossings 20  edge crossings per edge (capped at 1)
  space     15  wasted space: leaf-node area / bounding-box area below 10% is penalised
  labels    20  share of nodes whose label does not fit its box (approx. 7 px per char, 16 px per line)
Edges use the routed points from the renderer when given (render.py states); otherwise the
polyline source centre -> waypoints -> target centre.
uml_sequence: lifelines/actors are exempt from 'through', and crossings are not counted
(messages run across lifelines by design). A file without usable geometry scores 0.

Usage: python3 tools/layout_score.py FILE.drawio [--type DIAGRAM_TYPE]
Function: layout_score(path, diagram_type=None) -> dict
"""
import argparse, json, math, re, sys
from pathlib import Path
from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_drawio import cells, style_dict  # noqa: E402
from drawio_to_graph import clean_label  # noqa: E402

CONTAINERS = {"pool", "lane", "subProcess", "partition", "systemBoundary", "compositeState",
              "fragmentAlt", "fragmentOpt", "fragmentLoop", "fragmentPar", "Grouping", "Location"}
LABEL_OUTSIDE = re.compile(r"(Event|Gateway)$|^(actor|initialNode|activityFinal|flowFinal|initialState|finalState|"
                           r"choice|junction|history|Junction|decision|merge|fork|join|providedInterface|"
                           r"requiredInterface|port)$")
W = {"overlap": 25, "through": 20, "crossings": 20, "space": 15, "labels": 20}
CHAR_W, LINE_H = 7.0, 16.0


def _f(x, d=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return d


def _seg_intersect(p1, p2, p3, p4):
    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    d1, d2 = cross(p3, p4, p1), cross(p3, p4, p2)
    d3, d4 = cross(p1, p2, p3), cross(p1, p2, p4)
    return (d1 * d2 < 0) and (d3 * d4 < 0)


def _cross_pt(p1, p2, p3, p4):
    """Intersection point of two segments known to cross (for the detail overlay only)."""
    d = (p2[0] - p1[0]) * (p4[1] - p3[1]) - (p2[1] - p1[1]) * (p4[0] - p3[0])
    t = ((p3[0] - p1[0]) * (p4[1] - p3[1]) - (p3[1] - p1[1]) * (p4[0] - p3[0])) / (d or 1)
    return (p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1]))


def _seg_rect(p, q, r, shrink=2):
    x, y, w, h = r[0] + shrink, r[1] + shrink, r[2] - 2 * shrink, r[3] - 2 * shrink
    if w <= 0 or h <= 0:
        return False
    inside = lambda pt: x < pt[0] < x + w and y < pt[1] < y + h  # noqa: E731
    if inside(p) or inside(q):
        return True
    corners = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    return any(_seg_intersect(p, q, corners[i], corners[(i + 1) % 4]) for i in range(4))


def _overlap(a, b, tol=2):
    return a[0] + tol < b[0] + b[2] and b[0] + tol < a[0] + a[2] and a[1] + tol < b[1] + b[3] and b[1] + tol < a[1] + a[3]


def _contains(a, b):
    return a[0] <= b[0] and a[1] <= b[1] and a[0] + a[2] >= b[0] + b[2] and a[1] + a[3] >= b[1] + b[3]


def _label_fits(label, w, h, wrap):
    if not label:
        return True
    if not wrap:
        return max(len(l) for l in label.split("\n")) * CHAR_W <= w + 4
    words = label.split()
    if max(len(x) for x in words) * CHAR_W > w + 4:
        return False
    lines = math.ceil(len(label) * CHAR_W / max(w - 8, 1))
    return lines * LINE_H <= h + 4


def layout_score(path, diagram_type=None, states=None):
    """states: optional render geometry from render.py (routed edge points, absolute boxes)."""
    res = {"layout": 0.0, "pen": {}, "n_nodes": 0, "n_edges": 0, "error": None}
    try:
        root = etree.parse(str(path)).getroot()
    except Exception as e:  # noqa: BLE001
        res["error"] = f"parse: {e}"
        return res
    diag = next(root.iter("diagram"), None)
    if diag is None:
        res["error"] = "no diagram"
        return res
    cs = list(cells(diag))
    byid = {cid: (c, w) for cid, c, w in cs}
    rel = {}
    for cid, c, _w in cs:
        if c.get("vertex") == "1":
            g = c.find("mxGeometry")
            if g is not None and g.get("relative") != "1":
                rel[cid] = (_f(g.get("x")), _f(g.get("y")), _f(g.get("width")), _f(g.get("height")))

    absr = {}

    def absolute(cid, depth=0):
        if cid in absr:
            return absr[cid]
        x, y, w, h = rel[cid]
        p = byid[cid][0].get("parent")
        if p in rel and depth < 50:
            px, py, _, _ = absolute(p, depth + 1)
            x, y = x + px, y + py
        absr[cid] = (x, y, w, h)
        return absr[cid]

    nodes = {}
    for cid, c, w in cs:
        if c.get("vertex") != "1" or cid not in rel:
            continue
        st = style_dict(c.get("style"))
        t = st.get("dgType", "")
        raw = w.get("label") if w is not None and w.get("label") is not None else c.get("value")
        r = tuple(states["vertices"][cid]) if states and cid in states.get("vertices", {}) else absolute(cid)
        nodes[cid] = {"r": r, "type": t, "label": clean_label(raw),
                      "wrap": st.get("whiteSpace") == "wrap", "container": t in CONTAINERS}
    if not nodes or all(n["r"][2] <= 0 or n["r"][3] <= 0 for n in nodes.values()):
        res["error"] = "no geometry"
        return res
    parents = {byid[cid][0].get("parent") for cid in nodes}
    for cid in nodes:
        nodes[cid]["container"] = nodes[cid]["container"] or cid in parents
    leaves = {cid: n for cid, n in nodes.items() if not n["container"] and cid not in parents}
    seq = diagram_type == "uml_sequence"

    # overlap
    ids = list(leaves)
    over = set()
    for i in range(len(ids)):
        for j in range(i + 1, len(ids)):
            a, b = leaves[ids[i]]["r"], leaves[ids[j]]["r"]
            if _overlap(a, b):
                over.update((ids[i], ids[j]))
    p_over = len(over) / max(1, len(leaves))

    # edges as polylines
    def centre(r):
        return (r[0] + r[2] / 2, r[1] + r[3] / 2)

    edges = []
    for cid, c, _w in cs:
        if c.get("edge") != "1":
            continue
        s, t = c.get("source"), c.get("target")
        if s not in nodes or t not in nodes:
            continue
        g = c.find("mxGeometry")
        pts = []
        sp = tp = None
        if g is not None:
            for p in g.iter("mxPoint"):
                xy = (_f(p.get("x")), _f(p.get("y")))
                if p.get("as") == "sourcePoint":
                    sp = xy
                elif p.get("as") == "targetPoint":
                    tp = xy
            arr = g.find("Array")
            if arr is not None:
                pts = [(_f(p.get("x")), _f(p.get("y"))) for p in arr.iter("mxPoint")]
        poly = [sp if (seq and sp) else centre(nodes[s]["r"])] + pts + [tp if (seq and tp) else centre(nodes[t]["r"])]
        if states and len(states.get("edges", {}).get(cid, [])) >= 2:
            poly = [tuple(p) for p in states["edges"][cid]]
        edges.append((s, t, poly, cid))

    def segs(poly):
        return list(zip(poly, poly[1:]))

    # edges through nodes
    through, through_l = 0, []
    for s, t, poly, eid in edges:
        skip = {s, t}
        for cid, n in leaves.items():
            if cid in skip or (seq and n["type"] in ("lifeline", "actor")):
                continue
            if _contains(n["r"], nodes[s]["r"]) or _contains(n["r"], nodes[t]["r"]):
                continue
            if any(_seg_rect(p, q, n["r"]) for p, q in segs(poly)):
                through += 1
                through_l.append((eid, cid))
                break
    p_through = through / max(1, len(edges))

    # crossings
    cross, cross_l = 0, []
    if not seq:
        for i in range(len(edges)):
            for j in range(i + 1, len(edges)):
                a, b = edges[i], edges[j]
                if {a[0], a[1]} & {b[0], b[1]}:
                    continue
                hit = next(((p, q, u, v) for p, q in segs(a[2]) for u, v in segs(b[2])
                            if _seg_intersect(p, q, u, v)), None)
                if hit:
                    cross += 1
                    cross_l.append((a[3], b[3], _cross_pt(*hit)))
    p_cross = min(1.0, cross / max(1, len(edges)))

    # wasted space
    rs = [n["r"] for n in nodes.values()]
    x0, y0 = min(r[0] for r in rs), min(r[1] for r in rs)
    x1, y1 = max(r[0] + r[2] for r in rs), max(r[1] + r[3] for r in rs)
    bbox = max(1.0, (x1 - x0) * (y1 - y0))
    density = sum(n["r"][2] * n["r"][3] for n in leaves.values()) / bbox
    p_space = max(0.0, 1 - density / 0.10)

    # labels
    bad, bad_l = 0, []
    lab_nodes = [(cid, n) for cid, n in nodes.items() if not LABEL_OUTSIDE.search(n["type"]) and not n["container"]]
    for cid, n in lab_nodes:
        text = n["label"].split(" ") if n["type"] in ("class", "abstractClass", "interface", "enumeration") else None
        lab = n["label"] if text is None else n["label"][:60]
        if not _label_fits(lab, n["r"][2], n["r"][3] if text is None else max(n["r"][3], 30), n["wrap"]):
            bad += 1
            bad_l.append(cid)
    p_lab = bad / max(1, len(lab_nodes))

    pen = {"overlap": p_over, "through": p_through, "crossings": p_cross, "space": p_space, "labels": p_lab}
    res["pen"] = {k: round(v, 3) for k, v in pen.items()}
    res["layout"] = round(max(0.0, 100 - sum(W[k] * v for k, v in pen.items())), 1)
    res["n_nodes"], res["n_edges"] = len(nodes), len(edges)
    res["counts"] = {"overlapping_nodes": len(over), "edges_through_nodes": through, "crossings": cross,
                     "density": round(density, 3), "labels_overflow": bad}
    rnd = lambda v: round(v, 1)  # noqa: E731
    # per-item findings behind each penalty, for the leaderboard drill-down; never used in the score
    res["detail"] = {
        "nodes": [{"id": cid, "r": [rnd(v) for v in n["r"]], "type": n["type"], "label": n["label"][:80],
                   "container": n["container"]} for cid, n in nodes.items()],
        "edges": [{"id": eid, "s": s, "t": t, "pts": [[rnd(x), rnd(y)] for x, y in poly]} for s, t, poly, eid in edges],
        "overlap": sorted(over), "through": through_l,
        "crossings": [[a, b, [rnd(pt[0]), rnd(pt[1])]] for a, b, pt in cross_l],
        "bbox": [rnd(x0), rnd(y0), rnd(x1), rnd(y1)], "labels": bad_l, "seq": seq}
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--type")
    a = ap.parse_args()
    for f in a.files:
        print(f, json.dumps(layout_score(f, a.type)))
