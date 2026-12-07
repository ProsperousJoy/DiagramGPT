#!/usr/bin/env python3
"""Turn an answer key (key.json) into a draw.io file that follows the output convention (spec section 3).

Used as the "oracle" to test the harness (a perfect output must score 1.0) and as a reference
for what a correct output looks like. The layout is a simple layered grid, not a pretty one.

Usage: python3 tools/key_to_drawio.py data/tasks/<id>/key.json [--lang en|id] [-o out.drawio]
Function: key_to_drawio(key: dict, lang="en") -> str (XML)
"""
import argparse, json, math, sys
from collections import defaultdict
from pathlib import Path
from xml.sax.saxutils import quoteattr

CONTAINERS = {"pool", "lane", "subProcess", "partition", "systemBoundary", "compositeState",
              "fragmentAlt", "fragmentOpt", "fragmentLoop", "fragmentPar", "Grouping", "Location"}
SMALL = {"startEvent", "endEvent", "intermediateEvent", "messageStartEvent", "timerStartEvent",
         "messageEndEvent", "errorEndEvent", "terminateEndEvent", "messageIntermediateEvent",
         "timerIntermediateEvent", "boundaryEvent", "exclusiveGateway", "parallelGateway",
         "inclusiveGateway", "eventBasedGateway", "initialNode", "activityFinal", "flowFinal",
         "decision", "merge", "initialState", "finalState", "choice", "junction", "history", "Junction",
         "providedInterface", "requiredInterface", "port"}
BAR = {"fork", "join"}
SHAPE = {
    "Event": "ellipse;", "Gateway": "rhombus;", "decision": "rhombus;", "merge": "rhombus;",
    "choice": "rhombus;", "initialNode": "ellipse;fillColor=#000000;", "initialState": "ellipse;fillColor=#000000;",
    "activityFinal": "ellipse;shape=doubleEllipse;", "finalState": "ellipse;shape=doubleEllipse;",
    "flowFinal": "ellipse;", "junction": "ellipse;fillColor=#000000;", "history": "ellipse;",
    "Junction": "ellipse;fillColor=#000000;", "fork": "fillColor=#000000;", "join": "fillColor=#000000;",
    "actor": "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;",
    "lifeline": "shape=umlLifeline;perimeter=lifelinePerimeter;container=0;",
    "useCase": "ellipse;", "dataObject": "shape=note;", "dataStore": "shape=cylinder3;",
    "providedInterface": "ellipse;", "requiredInterface": "shape=requiredInterface;", "port": "",
    "component": "shape=component;", "artifact": "shape=note;", "objectNode": "",
    "class": "swimlane;fontStyle=1;", "abstractClass": "swimlane;fontStyle=3;",
    "interface": "swimlane;fontStyle=1;", "enumeration": "swimlane;fontStyle=1;",
}
EDGE_STYLE = {
    "messageFlow": "dashed=1;endArrow=open;", "association": "endArrow=none;", "Association": "endArrow=none;",
    "generalization": "endArrow=block;endFill=0;", "Specialization": "endArrow=block;endFill=0;",
    "realization": "dashed=1;endArrow=block;endFill=0;", "Realization": "dashed=1;endArrow=block;endFill=0;",
    "composition": "startArrow=diamondThin;startFill=1;endArrow=none;",
    "Composition": "startArrow=diamondThin;startFill=1;endArrow=none;",
    "aggregation": "startArrow=diamondThin;startFill=0;endArrow=none;",
    "Aggregation": "startArrow=diamondThin;startFill=0;endArrow=none;",
    "dependency": "dashed=1;endArrow=open;", "include": "dashed=1;endArrow=open;", "extend": "dashed=1;endArrow=open;",
    "replyMessage": "dashed=1;endArrow=open;", "asyncMessage": "endArrow=open;", "Access": "dashed=1;endArrow=open;",
    "Serving": "endArrow=open;", "Influence": "dashed=1;endArrow=open;", "Flow": "dashed=1;endArrow=block;",
}
CHAR_W, LINE_H, PAD, GAP = 7, 16, 20, 40


def _label(n, lang):
    return (n.get("label_id") if lang == "id" and n.get("label_id") is not None else n.get("label")) or ""


def _leaf_size(t, label, n):
    if t in SMALL:
        return 40, 40
    if t in BAR:
        return 80, 8
    if t == "actor":
        return 40, 70
    if t == "lifeline":
        return 140, 0  # height set later
    w = min(220, max(100, CHAR_W * len(label) + 2 * PAD))
    lines = max(1, math.ceil(CHAR_W * len(label) / (w - 2 * PAD)))
    h = max(50, LINE_H * lines + 24)
    if t in ("class", "abstractClass", "interface", "enumeration"):
        rows = len(n.get("attributes") or []) + len(n.get("operations") or [])
        longest = max([len(r) for r in (n.get("attributes") or []) + (n.get("operations") or [])] + [0])
        w = min(260, max(w, CHAR_W * longest + 2 * PAD))
        h = 30 + LINE_H * rows + 10
    return w, h


def _layers(key):
    """Longest-path layer per node over all edges (cycles broken by DFS order)."""
    succ = defaultdict(list)
    for e in key["edges"]:
        succ[e["source"]].append(e["target"])
    layer, state = {}, {}

    def visit(u, d):
        if state.get(u) == 1:
            return
        if layer.get(u, -1) >= d and state.get(u) == 2:
            return
        layer[u] = max(layer.get(u, 0), d)
        state[u] = 1
        for v in succ[u]:
            if d + 1 < 60:
                visit(v, layer[u] + 1)
        state[u] = 2

    indeg = defaultdict(int)
    for e in key["edges"]:
        indeg[e["target"]] += 1
    for n in key["nodes"]:
        if indeg[n["id"]] == 0:
            visit(n["id"], 0)
    for n in key["nodes"]:
        layer.setdefault(n["id"], 0)
    return layer


def key_to_drawio(key, lang="en"):
    nodes = {n["id"]: n for n in key["nodes"]}
    kids = defaultdict(list)
    for n in key["nodes"]:
        kids[n.get("parent")].append(n["id"])
    layer = _layers(key)
    geo = {}  # id -> [x, y, w, h] relative to parent
    seq = key.get("diagram_type") == "uml_sequence"

    def size(nid):
        n = nodes[nid]
        if not kids[nid]:
            w, h = _leaf_size(n["type"], _label(n, lang), n)
            geo[nid] = [0, 0, w, h]
            return w, h
        w, h = place(kids[nid], top=30)
        geo[nid] = [0, 0, max(w, 160), h]
        return geo[nid][2], geo[nid][3]

    def place(ids, top=0):
        """Lay out ids (siblings); return content size. Lanes stack vertically, others by layer."""
        for i in ids:
            size(i)
        if ids and all(nodes[i]["type"] == "lane" for i in ids):
            width = max(geo[i][2] for i in ids)
            y = top
            for i in ids:
                geo[i][0], geo[i][1], geo[i][2] = 30, y, width
                y += geo[i][3]
            return width + 30, y
        cols = defaultdict(list)
        for i in ids:
            cols[layer[i]].append(i)
        x, maxh = PAD, 0
        for c in sorted(cols):
            y = top + PAD
            colw = max(geo[i][2] for i in cols[c])
            for i in cols[c]:
                geo[i][0], geo[i][1] = x + (colw - geo[i][2]) / 2, y
                y += geo[i][3] + GAP
            maxh = max(maxh, y - GAP + PAD)
            x += colw + GAP
        return x - GAP + PAD, maxh

    if seq:
        parts = [i for i in kids[None] if nodes[i]["type"] in ("actor", "lifeline")]
        frags = [i for i in kids[None] if i not in parts]
        msgs = sorted([e for e in key["edges"]], key=lambda e: e.get("order") or 0)
        height = 120 + 40 * (len(msgs) + 1)
        x = PAD
        for i in parts:
            w, _ = _leaf_size(nodes[i]["type"], "", nodes[i])
            w = max(w, CHAR_W * len(_label(nodes[i], lang)) + 2 * PAD)
            geo[i] = [x, PAD, w, height if nodes[i]["type"] == "lifeline" else 70]
            x += w + GAP
        for k, i in enumerate(frags):
            geo[i] = [PAD, height + PAD + k * 80, max(200, x - GAP), 60]
    else:
        place(kids[None])
        seq_msgs = []

    def absolute(nid):
        x, y = geo[nid][0], geo[nid][1]
        p = nodes[nid].get("parent")
        while p is not None:
            x, y = x + geo[p][0], y + geo[p][1]
            p = nodes[p].get("parent")
        return x, y

    out = ['<mxfile host="DiagramGPT-oracle"><diagram id="d1" name="Page-1"><mxGraphModel><root>',
           '<mxCell id="0"/><mxCell id="1" parent="0"/>']

    def shape(t):
        if t in SHAPE:
            return SHAPE[t]
        if t.endswith("Event"):
            return SHAPE["Event"]
        if t.endswith("Gateway"):
            return SHAPE["Gateway"]
        if t in CONTAINERS:
            return "swimlane;horizontal=%d;" % (0 if t in ("pool", "lane") else 1)
        return "rounded=1;"

    def emit(nid):
        n = nodes[nid]
        x, y, w, h = geo[nid]
        st = shape(n["type"]) + "whiteSpace=wrap;html=1;dgType=%s;" % n["type"]
        parent = n.get("parent") or "1"
        out.append('<mxCell id=%s value=%s style=%s vertex="1" parent=%s>'
                   '<mxGeometry x="%g" y="%g" width="%g" height="%g" as="geometry"/></mxCell>'
                   % (quoteattr(nid), quoteattr(_label(n, lang)), quoteattr(st), quoteattr(parent), x, y, w, h))
        for k in kids[nid]:
            emit(k)

    for nid in kids[None]:
        emit(nid)
    for e in key["edges"]:
        st = "edgeStyle=orthogonalEdgeStyle;html=1;" + EDGE_STYLE.get(e["type"], "endArrow=block;") + \
             "dgType=%s;" % e["type"]
        lab = (e.get("label_id") if lang == "id" and e.get("label_id") is not None else e.get("label")) or ""
        pts = ""
        if seq:
            st = st.replace("edgeStyle=orthogonalEdgeStyle;", "") + "dgOrder=%d;" % (e.get("order") or 0)
            y = 120 + 40 * (e.get("order") or 0)
            sx = absolute(e["source"])[0] + geo[e["source"]][2] / 2
            tx = absolute(e["target"])[0] + geo[e["target"]][2] / 2
            pts = ('<mxPoint x="%g" y="%g" as="sourcePoint"/><mxPoint x="%g" y="%g" as="targetPoint"/>'
                   % (sx, y, tx, y))
        out.append('<mxCell id=%s value=%s style=%s edge="1" parent="1" source=%s target=%s>'
                   '<mxGeometry relative="1" as="geometry">%s</mxGeometry></mxCell>'
                   % (quoteattr(e["id"]), quoteattr(lab), quoteattr(st), quoteattr(e["source"]),
                      quoteattr(e["target"]), pts))
    out.append("</root></mxGraphModel></diagram></mxfile>")
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("key")
    ap.add_argument("--lang", default="en", choices=["en", "id"])
    ap.add_argument("-o", "--out")
    a = ap.parse_args(argv)
    xml = key_to_drawio(json.loads(Path(a.key).read_text()), a.lang)
    if a.out:
        Path(a.out).write_text(xml)
    else:
        print(xml)


if __name__ == "__main__":
    sys.exit(main())
