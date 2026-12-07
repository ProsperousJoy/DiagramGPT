"""Render the intermediate graph (see inter.py) to an uncompressed draw.io file with auto-layout.

render(inter, diagram_type) -> XML string
CLI: python approaches/jabriel/render.py graph.json --type uml_class -o out.drawio
     (graph.json may be an intermediate graph or a key.json; keys are converted first)

Layout (no LLM involved, "tool-layout"):
- flow diagrams (BPMN, activity, state, component): layered left-to-right (Sugiyama-style:
  cycle breaking, longest-path ranks, barycenter ordering).
- class: layered top-to-bottom, superclasses/interfaces on top.
- BPMN pools/lanes and activity partitions: horizontal swimlane bands sharing columns.
- ArchiMate: one horizontal band per layer (motivation, strategy, business, application,
  technology, physical, implementation), each band laid out left-to-right.
- use case: actors left/right of the system boundary.
- sequence: lifelines in a row, messages stacked top-down in their order.
"""
import argparse
import json
import math
from collections import defaultdict
from xml.sax.saxutils import quoteattr

# ----------------------------------------------------------------------------- sizes & styles
CHAR_W = 7.0          # approx. px per character at fontSize 12
HEADER = 30           # swimlane header thickness
PAD = 20              # padding inside containers
GAP_MAIN, GAP_CROSS = 60, 30

EVENT_TYPES = {"startEvent", "endEvent", "intermediateEvent", "messageStartEvent",
               "timerStartEvent", "messageEndEvent", "errorEndEvent", "terminateEndEvent",
               "messageIntermediateEvent", "timerIntermediateEvent", "boundaryEvent"}
GATEWAYS = {"exclusiveGateway", "parallelGateway", "inclusiveGateway", "eventBasedGateway"}
SWIMLANES = {"lane", "partition"}
LEFT_HEADER = {"pool", "lane", "partition"}

ARCHI_LAYERS = [
    ("motivation", "#CCCCFF", ["Stakeholder", "Driver", "Assessment", "Goal", "Outcome", "Principle",
                               "Requirement", "Constraint", "Meaning", "Value"]),
    ("strategy", "#F5DEAA", ["Resource", "Capability", "ValueStream", "CourseOfAction"]),
    ("business", "#FFFFB5", ["BusinessActor", "BusinessRole", "BusinessCollaboration", "BusinessInterface",
                             "BusinessProcess", "BusinessFunction", "BusinessInteraction", "BusinessEvent",
                             "BusinessService", "BusinessObject", "Contract", "Representation", "Product"]),
    ("application", "#B5FFFF", ["ApplicationComponent", "ApplicationCollaboration", "ApplicationInterface",
                                "ApplicationFunction", "ApplicationInteraction", "ApplicationProcess",
                                "ApplicationEvent", "ApplicationService", "DataObject"]),
    ("technology", "#C9E7B7", ["Node", "Device", "SystemSoftware", "TechnologyCollaboration",
                               "TechnologyInterface", "Path", "CommunicationNetwork", "TechnologyFunction",
                               "TechnologyProcess", "TechnologyInteraction", "TechnologyEvent",
                               "TechnologyService", "Artifact"]),
    ("physical", "#C9E7B7", ["Equipment", "Facility", "DistributionNetwork", "Material"]),
    ("implementation", "#FFE0E0", ["WorkPackage", "Deliverable", "ImplementationEvent", "Plateau", "Gap"]),
    ("other", "#FFFFFF", ["Location", "Grouping", "Junction"]),
]
ARCHI_LAYER_OF = {t: i for i, (_, _, ts) in enumerate(ARCHI_LAYERS) for t in ts}
ARCHI_COLOR = {t: c for _, c, ts in ARCHI_LAYERS for t in ts}


def text_box(label, min_w=100, max_w=200, base_h=50):
    """Width/height so the label fits inside the box (layout metric penalises overflow)."""
    n = len(label or "")
    w = max(min_w, min(max_w, n * CHAR_W + 24))
    lines = max(1, math.ceil(n * CHAR_W / (w - 16)))
    return w, max(base_h, 18 * lines + 22)


def node_size(t, label, dtype):
    if t in EVENT_TYPES or t in ("initialNode", "activityFinal", "flowFinal", "initialState",
                                 "finalState", "junction", "history"):
        return 36, 36
    if t in GATEWAYS or t in ("decision", "merge", "choice"):
        return 50, 50
    if t in ("fork", "join"):
        return 10, 80
    if t == "actor":
        return 40, 70
    if t in ("providedInterface", "requiredInterface"):
        return 30, 30
    if t == "port":
        return 20, 20
    if t in ("dataObject",):
        return 40, 50
    if t == "dataStore":
        return 50, 50
    if t == "Junction":
        return 16, 16
    if t in ("class", "abstractClass", "interface", "enumeration"):
        w, h = text_box(label, 140, 220, 40)
        return w, h + (16 if t in ("interface", "enumeration") else 0)
    if t == "useCase":
        return text_box(label, 140, 200, 60)
    if dtype == "archimate":
        return text_box(label, 130, 190, 55)
    return text_box(label)


ARROW = {
    # BPMN
    "sequenceFlow": "endArrow=block;endFill=1;",
    "messageFlow": "dashed=1;startArrow=oval;startFill=0;endArrow=block;endFill=0;",
    # UML
    "aggregation": "startArrow=diamondThin;startFill=0;startSize=14;endArrow=none;",
    "composition": "startArrow=diamondThin;startFill=1;startSize=14;endArrow=none;",
    "generalization": "endArrow=block;endFill=0;endSize=12;",
    "realization": "dashed=1;endArrow=block;endFill=0;endSize=12;",
    "dependency": "dashed=1;endArrow=open;",
    "include": "dashed=1;endArrow=open;",
    "extend": "dashed=1;endArrow=open;",
    "controlFlow": "endArrow=open;",
    "objectFlow": "endArrow=open;",
    "transition": "endArrow=open;",
    "provides": "endArrow=none;",
    "requires": "endArrow=none;",
    "assembly": "endArrow=open;",
    "syncMessage": "endArrow=block;endFill=1;",
    "asyncMessage": "endArrow=open;",
    "replyMessage": "dashed=1;endArrow=open;",
    "createMessage": "dashed=1;endArrow=open;",
    # ArchiMate
    "Composition": "startArrow=diamondThin;startFill=1;startSize=14;endArrow=none;",
    "Aggregation": "startArrow=diamondThin;startFill=0;startSize=14;endArrow=none;",
    "Assignment": "startArrow=oval;startFill=1;endArrow=block;endFill=1;",
    "Realization": "dashed=1;endArrow=block;endFill=0;",
    "Serving": "endArrow=open;",
    "Access": "dashed=1;dashPattern=1 4;endArrow=open;",
    "Influence": "dashed=1;endArrow=open;",
    "Triggering": "endArrow=block;endFill=1;",
    "Flow": "dashed=1;dashPattern=6 4;endArrow=block;endFill=1;",
    "Specialization": "endArrow=block;endFill=0;",
    "Association": "endArrow=none;",
}


def edge_style(t, dtype):
    if t == "association":
        a = "endArrow=none;" if dtype == "uml_usecase" else (
            "dashed=1;dashPattern=1 3;endArrow=open;" if dtype.startswith("bpmn") else "endArrow=open;")
    else:
        a = ARROW.get(t, "endArrow=open;")
    routing = "" if dtype == "uml_sequence" else "edgeStyle=orthogonalEdgeStyle;rounded=0;"
    return f"{routing}html=1;{a}"


def node_style(t, dtype):
    s = "whiteSpace=wrap;html=1;"
    if t in ("startEvent", "messageStartEvent", "timerStartEvent"):
        return s + "ellipse;aspect=fixed;"
    if t in ("endEvent", "messageEndEvent", "errorEndEvent", "terminateEndEvent"):
        return s + "ellipse;aspect=fixed;strokeWidth=3;"
    if t in EVENT_TYPES:
        return s + "ellipse;aspect=fixed;double=1;"
    if t in GATEWAYS or t in ("decision", "merge", "choice"):
        return s + "rhombus;" + ("labelPosition=center;verticalLabelPosition=top;verticalAlign=bottom;"
                                 if t in GATEWAYS else "")
    if t in ("task", "userTask", "serviceTask", "manualTask", "sendTask", "receiveTask", "scriptTask",
             "businessRuleTask", "callActivity", "action", "state"):
        return s + "rounded=1;arcSize=20;" + ("strokeWidth=3;" if t == "callActivity" else "")
    if t == "subProcess":
        return s + "rounded=1;arcSize=10;container=1;verticalAlign=top;"
    if t == "dataObject":
        return s + "shape=note;size=12;labelPosition=center;verticalLabelPosition=bottom;verticalAlign=top;"
    if t == "dataStore":
        return s + "shape=cylinder3;labelPosition=center;verticalLabelPosition=bottom;verticalAlign=top;"
    if t in ("pool", "lane", "partition"):
        return s + "swimlane;horizontal=0;startSize=30;container=1;collapsible=0;"
    if t in ("initialNode", "initialState"):
        return s + "ellipse;aspect=fixed;fillColor=#000000;labelPosition=center;verticalLabelPosition=bottom;verticalAlign=top;"
    if t in ("activityFinal", "finalState"):
        return s + "ellipse;aspect=fixed;double=1;fillColor=#000000;labelPosition=center;verticalLabelPosition=bottom;verticalAlign=top;"
    if t == "flowFinal":
        return s + "shape=sumEllipse;perimeter=ellipsePerimeter;"
    if t in ("fork", "join"):
        return s + "fillColor=#000000;labelPosition=right;align=left;"
    if t == "objectNode":
        return s
    if t == "actor":
        return s + "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;"
    if t == "useCase":
        return s + "ellipse;"
    if t in ("systemBoundary", "compositeState", "Grouping"):
        extra = "rounded=1;" if t == "compositeState" else ("dashed=1;" if t == "Grouping" else "")
        return s + extra + "container=1;verticalAlign=top;fontStyle=1;"
    if t in ("history", "junction"):
        return s + "ellipse;aspect=fixed;"
    if t == "class":
        return s + "fontStyle=1;"
    if t == "abstractClass":
        return s + "fontStyle=3;"
    if t in ("interface", "enumeration"):
        return s
    if t == "component":
        return s + "shape=component;align=left;spacingLeft=36;"
    if t == "providedInterface":
        return s + "ellipse;aspect=fixed;labelPosition=center;verticalLabelPosition=bottom;verticalAlign=top;"
    if t == "requiredInterface":
        return s + "shape=requiredInterface;direction=west;labelPosition=center;verticalLabelPosition=bottom;verticalAlign=top;"
    if t == "port":
        return s
    if t == "artifact":
        return s + "shape=note;size=14;"
    if t.startswith("fragment"):
        return s + "shape=umlFrame;width=70;height=26;container=1;"
    if dtype == "archimate":
        return s + f"rounded=1;arcSize=8;fillColor={ARCHI_COLOR.get(t, '#FFFFFF')};"
    return s


def cell_value(t, label):
    if t == "interface":
        return "«interface»<br>" + label
    if t == "enumeration":
        return "«enumeration»<br>" + label
    return label


# ----------------------------------------------------------------------------- layered layout
def layered(ids, links, sizes, direction="LR", routes=None):
    """Sugiyama-style layout. Returns ({id: (x, y)}, (W, H)) with top-left positions.

    If `routes` is a dict, it receives {(a, b): [(x, y), ...]} waypoints for links that span
    more than one rank (through dummy nodes) and for back edges (routed around the nodes).
    """
    ids = list(ids)
    if not ids:
        return {}, (0, 0)
    sizes = dict(sizes)
    real = list(ids)
    idx = {v: i for i, v in enumerate(ids)}
    succ = defaultdict(list)
    for a, b in links:
        if a in idx and b in idx and a != b and b not in succ[a]:
            succ[a].append(b)
    # 1. break cycles: DFS, drop back edges
    state, dag = {}, defaultdict(list)

    def dfs(v):
        state[v] = 1
        for w in succ[v]:
            if state.get(w) == 1:
                continue
            dag[v].append(w)
            if w not in state:
                dfs(w)
        state[v] = 2
    has_in = {b for a in ids for b in succ[a]}
    for v in [v for v in ids if v not in has_in] + ids:
        if v not in state:
            dfs(v)
    # 2. longest-path ranks
    indeg = defaultdict(int)
    for a in ids:
        for b in dag[a]:
            indeg[b] += 1
    rank = {v: 0 for v in ids}
    queue = [v for v in ids if indeg[v] == 0]
    while queue:
        v = queue.pop(0)
        for w in dag[v]:
            rank[w] = max(rank[w], rank[v] + 1)
            indeg[w] -= 1
            if indeg[w] == 0:
                queue.append(w)
    # 2b. dummy nodes on links spanning more than one rank
    lr = direction == "LR"
    chains, back = {}, []
    nb = defaultdict(set)
    for a, b in dict.fromkeys((a, b) for a, b in links if a in idx and b in idx and a != b):
        u, v = (a, b) if rank[a] < rank[b] else (b, a)
        if rank[a] >= rank[b] and rank[v] - rank[u] <= 1:
            back.append((a, b))
            continue
        prev, chain = u, []
        for r in range(rank[u] + 1, rank[v]):
            d = f"__d{len(rank)}"
            rank[d] = r
            sizes[d] = (0, 14) if lr else (14, 0)
            ids.append(d)
            nb[prev].add(d)
            nb[d].add(prev)
            chain.append(d)
            prev = d
        nb[prev].add(v)
        nb[v].add(prev)
        if chain:
            chains[(a, b)] = chain if u == a else chain[::-1]
    # 3. order inside ranks by barycenter sweeps
    layers = defaultdict(list)
    for v in ids:
        layers[rank[v]].append(v)
    pos = {}
    for r in layers:
        for i, v in enumerate(layers[r]):
            pos[v] = i
    maxr = max(layers)
    for sweep in range(6):
        down = sweep % 2 == 0
        for r in (range(1, maxr + 1) if down else range(maxr - 1, -1, -1)):
            def bary(v):
                ref = [pos[u] for u in nb[v] if (rank[u] < r if down else rank[u] > r)]
                return sum(ref) / len(ref) if ref else pos[v]
            layers[r].sort(key=lambda v: (bary(v), pos[v]))
            for i, v in enumerate(layers[r]):
                pos[v] = i
    # 4. coordinates (main axis = ranks, cross axis = order)
    main = lambda v: sizes[v][0] if lr else sizes[v][1]   # noqa: E731
    cross = lambda v: sizes[v][1] if lr else sizes[v][0]  # noqa: E731
    col_main = {r: max(main(v) for v in layers[r]) for r in layers}
    off, m = {}, 0
    for r in range(maxr + 1):
        off[r] = m
        m += col_main.get(r, 0) + GAP_MAIN
    center = {}
    for r in range(maxr + 1):
        prev_end = -1e9
        for v in layers.get(r, []):
            ref = [center[u] for u in nb[v] if u in center]
            want = sum(ref) / len(ref) if ref else (prev_end + GAP_CROSS + cross(v) / 2 if prev_end > -1e9 else cross(v) / 2)
            c = max(want, prev_end + GAP_CROSS + cross(v) / 2) if prev_end > -1e9 else want
            center[v] = c
            prev_end = c + cross(v) / 2
    lo = min(center[v] - cross(v) / 2 for v in ids)
    out = {}
    for v in ids:
        mm = off[rank[v]] + (col_main[rank[v]] - main(v)) / 2
        cc = center[v] - cross(v) / 2 - lo
        out[v] = (mm, cc) if lr else (cc, mm)
    centre = {v: (out[v][0] + sizes[v][0] / 2, out[v][1] + sizes[v][1] / 2) for v in ids}
    W = max(out[v][0] + sizes[v][0] for v in real)
    H = max(out[v][1] + sizes[v][1] for v in real)
    if routes is not None:
        for (a, b), chain in chains.items():
            routes[(a, b)] = [centre[d] for d in chain]
        # back edges: leave a's far side, run beyond both boxes, enter b's far side
        for k, (a, b) in enumerate(back):
            off = 18 + 10 * (k % 3)
            if lr:
                y = max(out[a][1] + sizes[a][1], out[b][1] + sizes[b][1]) + off
                routes[(a, b)] = [(centre[a][0], y), (centre[b][0], y)]
                H = max(H, y + 10)
            else:
                x = max(out[a][0] + sizes[a][0], out[b][0] + sizes[b][0]) + off
                routes[(a, b)] = [(x, centre[a][1]), (x, centre[b][1])]
                W = max(W, x + 10)
    return {v: out[v] for v in real}, (W, H)


# ----------------------------------------------------------------------------- renderer
class Renderer:
    def __init__(self, g, dtype):
        self.dtype = dtype
        self.nodes = {n["id"]: n for n in g["nodes"]}
        self.order = [n["id"] for n in g["nodes"]]
        self.edges = g["edges"]
        self.children = defaultdict(list)
        for nid in self.order:
            p = self.nodes[nid].get("parent")
            self.children[p if p in self.nodes else None].append(nid)
        self.pos, self.size = {}, {}
        self.extra_style = {}
        self.edge_points = {}
        self.routes = {}           # (a, b) -> (container or None, [(x, y) relative to it])

    def t(self, nid):
        return self.nodes[nid]["type"]

    def lab(self, nid):
        return self.nodes[nid].get("label") or ""

    def is_container(self, nid):
        return any(self.t(c) != "boundaryEvent" for c in self.children[nid]) or \
            self.t(nid) in ("pool", "lane", "partition", "systemBoundary")

    def ancestor_in(self, nid, allowed):
        seen = set()
        while nid is not None and nid not in allowed and nid not in seen:
            seen.add(nid)
            nid = self.nodes[nid].get("parent") if nid in self.nodes else None
        return nid if nid in allowed else None

    def links_among(self, allowed):
        out = []
        for e in self.edges:
            a, b = self.ancestor_in(e["source"], allowed), self.ancestor_in(e["target"], allowed)
            if a and b and a != b:
                if e["type"] in ("generalization", "realization", "Specialization") and self.dtype != "archimate" \
                        or e["type"] == "Specialization":
                    a, b = b, a                      # parents on top
                out.append((a, b))
        return out

    # -- sizes / layout of one element (recursive for containers)
    def measure(self, nid):
        if nid in self.size:
            return self.size[nid]
        t = self.t(nid)
        if not self.is_container(nid):
            self.size[nid] = node_size(t, self.lab(nid), self.dtype)
        elif any(self.t(c) in SWIMLANES for c in self.children[nid]):
            self.size[nid] = self.swimlanes(nid)
        else:
            kids = [c for c in self.children[nid] if self.t(c) != "boundaryEvent"]
            for c in kids:
                self.measure(c)
            rts = {}
            pos, (w, h) = layered(kids, self.links_among(set(kids)), self.size, self.flow_dir(), rts)
            left = HEADER if t in LEFT_HEADER else 0
            top = 0 if t in LEFT_HEADER else HEADER
            self.place(pos, rts, PAD + left, PAD + top, nid)
            min_w = text_box(self.lab(nid), 120, 400, 0)[0]
            self.size[nid] = (max(w + 2 * PAD + left, min_w), max(h + 2 * PAD + top, 60))
        self.place_boundary_events(nid)
        return self.size[nid]

    def place_boundary_events(self, host):
        bes = [c for c in self.children[host] if self.t(c) == "boundaryEvent"]
        w, h = self.size[host]
        for i, b in enumerate(bes):
            self.size[b] = (30, 30)
            self.pos[b] = (w - 40 - i * 36, h - 15)

    def place(self, pos, rts, dx, dy, container):
        for n, (x, y) in pos.items():
            self.pos[n] = (x + dx, y + dy)
        for k, pts in rts.items():
            self.routes[k] = (container, [(x + dx, y + dy) for x, y in pts])

    def abs_xy(self, nid):
        """Absolute top-left of a node (positions are relative to the parent cell)."""
        x, y = 0, 0
        while nid in self.nodes:
            px, py = self.pos.get(nid, (0, 0))
            x, y = x + px, y + py
            nid = self.nodes[nid].get("parent")
        return x, y

    def flow_dir(self):
        return "TB" if self.dtype == "uml_class" else "LR"

    def swimlanes(self, cid):
        """Container whose children are lanes/partitions: bands sharing global columns."""
        lanes = [c for c in self.children[cid] if self.t(c) in SWIMLANES]
        loose = [c for c in self.children[cid] if self.t(c) not in SWIMLANES and self.t(c) != "boundaryEvent"]
        members = {ln: [c for c in self.children[ln] if self.t(c) != "boundaryEvent"] for ln in lanes}
        if loose:
            members[lanes[0]] = members[lanes[0]] + loose
        leaves = [c for ln in lanes for c in members[ln]]
        for c in leaves:
            self.measure(c)
        pos, _ = layered(leaves, self.links_among(set(leaves)), self.size, "LR")
        # columns from layered x positions
        xs = sorted({round(pos[c][0]) for c in leaves})
        col = {c: xs.index(round(pos[c][0])) for c in leaves}
        col_w = defaultdict(float)
        for c in leaves:
            col_w[col[c]] = max(col_w[col[c]], self.size[c][0])
        col_x, x = {}, HEADER + PAD
        for k in range(len(xs)):
            col_x[k] = x
            x += col_w[k] + GAP_MAIN
        lane_w = x - GAP_MAIN + PAD
        y_lane = 0
        for ln in lanes:
            stack = defaultdict(float)
            by_col = defaultdict(list)
            for c in sorted(members[ln], key=lambda c: pos[c][1]):
                by_col[col[c]].append(c)
            lane_h = 0
            for k, cs in by_col.items():
                yy = PAD
                for c in cs:
                    w, h = self.size[c]
                    self.pos[c] = (col_x[k] + (col_w[k] - w) / 2, yy)
                    yy += h + GAP_CROSS
                stack[k] = yy - GAP_CROSS + PAD
                lane_h = max(lane_h, stack[k])
            lane_h = max(lane_h, 100)
            # centre each column vertically in its lane
            for k, cs in by_col.items():
                dy = (lane_h - stack[k]) / 2
                for c in cs:
                    self.pos[c] = (self.pos[c][0], self.pos[c][1] + dy)
            self.size[ln] = (lane_w, lane_h)
            self.pos[ln] = (HEADER, y_lane)
            self.place_boundary_events(ln)
            y_lane += lane_h
        return (HEADER + lane_w, y_lane)

    # -- top level per diagram family
    def layout(self):
        top = self.children[None]
        d = self.dtype
        if d == "uml_sequence":
            return self.layout_sequence(top)
        if d == "archimate":
            return self.layout_archimate(top)
        if d == "uml_usecase":
            return self.layout_usecase(top)
        if d.startswith("bpmn") and any(self.t(n) == "pool" for n in top):
            return self.layout_pools(top)
        if d == "uml_activity" and any(self.t(n) == "partition" for n in top):
            return self.layout_partitions(top)
        for n in top:
            self.measure(n)
        rts = {}
        pos, _ = layered(top, self.links_among(set(top)), self.size, self.flow_dir(), rts)
        self.place(pos, rts, 40, 40, None)

    def layout_pools(self, top):
        pools = [n for n in top if self.t(n) == "pool"]
        others = [n for n in top if self.t(n) != "pool"]
        for n in top:
            self.measure(n)
        width = max([self.size[p][0] for p in pools if self.children[p]] + [600])
        y = 40
        if others:
            rts = {}
            pos, (_, h) = layered(others, self.links_among(set(others)), self.size, "LR", rts)
            self.place(pos, rts, 40, y, None)
            y += h + 60
        for p in pools:
            if not self.children[p]:
                self.size[p] = (width, 80)
            else:
                self.stretch_pool(p, width)
            self.pos[p] = (40, y)
            y += self.size[p][1] + 40

    def stretch_pool(self, p, width):
        w, h = self.size[p]
        self.size[p] = (width, h)
        for ln in self.children[p]:
            if self.t(ln) == "lane":
                self.size[ln] = (width - HEADER, self.size[ln][1])

    def layout_partitions(self, top):
        """Top-level activity partitions: treat the diagram as one pool of lanes."""
        fake = "__activity__"
        self.nodes[fake] = {"id": fake, "type": "pool", "label": "", "parent": None}
        self.children[fake] = top
        self.swimlanes(fake)
        loose = [n for n in top if self.t(n) not in SWIMLANES]
        for n in top:
            x, y = self.pos[n] if n in self.pos else (0, 0)
            self.pos[n] = (x + 40 - (HEADER if n in loose else 0), y + 40)
        del self.nodes[fake], self.children[fake]

    def layout_archimate(self, top):
        for n in top:
            self.measure(n)
        bands = defaultdict(list)
        for n in top:
            bands[ARCHI_LAYER_OF.get(self.t(n), len(ARCHI_LAYERS) - 1)].append(n)
        y = 40
        for k in sorted(bands):
            ns = bands[k]
            rts = {}
            pos, (_, h) = layered(ns, self.links_among(set(ns)), self.size, "LR", rts)
            self.place(pos, rts, 40, y, None)
            y += h + 80

    def layout_usecase(self, top):
        actors = [n for n in top if self.t(n) == "actor"]
        rest = [n for n in top if self.t(n) != "actor"]
        for n in top:
            self.measure(n)
        x, y_rest = 40, 40
        col_w = max([self.size[a][0] for a in actors] + [0]) + 60
        x_box = x + col_w
        rts = {}
        pos, (w, h) = layered(rest, self.links_among(set(rest)), self.size, "TB", rts)
        self.place(pos, rts, x_box, y_rest, None)

        def abs_center(nid):          # absolute centre of a node inside the boundary
            cx, cy = self.pos[nid][0] + self.size[nid][0] / 2, self.pos[nid][1] + self.size[nid][1] / 2
            p = self.nodes[nid].get("parent")
            while p in self.nodes:
                cx, cy = cx + self.pos[p][0], cy + self.pos[p][1]
                p = self.nodes[p].get("parent")
            return cx, cy
        mid_x = x_box + w / 2
        want, side = {}, {}
        for a in actors:
            pts = [abs_center(e["target"] if e["source"] == a else e["source"]) for e in self.edges
                   if a in (e["source"], e["target"]) and {e["source"], e["target"]} - {a} <= set(self.pos)]
            want[a] = sum(p[1] for p in pts) / len(pts) if pts else y_rest
            side[a] = "R" if pts and sum(p[0] for p in pts) / len(pts) > mid_x else "L"
        if actors and all(s == "L" for s in side.values()) and len(actors) > 2:
            for a in sorted(actors, key=lambda a: want[a])[1::2]:
                side[a] = "R"           # keep both sides used when there are many actors
        for s, xs in (("L", x), ("R", x_box + w + 60)):
            prev = -1e9
            for a in sorted([a for a in actors if side[a] == s], key=lambda a: want[a]):
                aw, ah = self.size[a]
                y = max(want[a] - ah / 2, prev + 40)
                self.pos[a] = (xs + (col_w - 60 - aw) / 2, y)
                prev = y + ah

    def layout_sequence(self, top):
        lifelines = [n for n in top if self.t(n) in ("actor", "lifeline")]
        frags = [n for n in top if self.t(n).startswith("fragment")]
        others = [n for n in top if n not in lifelines and n not in frags]
        step = 50
        n_msg = len(self.edges)
        life_h = 60 + (n_msg + 1) * step
        x = 40
        for ln in lifelines:
            w = max(110, text_box(self.lab(ln), 110, 180, 0)[0])
            self.size[ln] = (w, life_h)
            self.pos[ln] = (x, 40)
            if self.t(ln) == "actor":
                self.extra_style[ln] = "participant=umlActor;"
            x += w + 80
        total_w = x - 80
        for i, e in enumerate(self.edges, 1):
            f = (40 + i * step) / life_h
            self.edge_points[i] = f
        y = 40 + life_h + 40
        for fr in frags:
            for c in self.children[fr]:
                self.measure(c)
            self.size[fr] = (max(total_w - 40, 200), 80)
            self.pos[fr] = (40, y)
            y += 100
        for n in others:
            self.measure(n)
            self.pos[n] = (40, y)
            y += self.size[n][1] + 30

    # -- XML
    def xml(self):
        self.layout()
        ids = {nid: f"n{i}" for i, nid in enumerate(self.order, 1)}
        cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']

        def emit(nid):
            n = self.nodes[nid]
            t = n["type"]
            x, y = self.pos.get(nid, (0, 0))
            w, h = self.size.get(nid) or node_size(t, self.lab(nid), self.dtype)
            p = n.get("parent")
            parent = ids[p] if p in ids else "1"
            style = node_style(t, self.dtype)
            if self.dtype == "uml_sequence" and t in ("actor", "lifeline"):
                style = ("html=1;whiteSpace=wrap;shape=umlLifeline;perimeter=lifelinePerimeter;container=1;"
                         "collapsible=0;recursiveResize=0;size=40;" + self.extra_style.get(nid, ""))
            style += f"dgType={t};"
            cells.append(f'<mxCell id="{ids[nid]}" value={quoteattr(cell_value(t, self.lab(nid)))} '
                         f'style={quoteattr(style)} vertex="1" parent="{parent}">'
                         f'<mxGeometry x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" as="geometry"/>'
                         f'</mxCell>')
            for c in self.children[nid]:
                emit(c)
        for nid in self.children[None]:
            emit(nid)
        for i, e in enumerate(self.edges, 1):
            if e["source"] not in ids or e["target"] not in ids:
                continue
            st = edge_style(e["type"], self.dtype)
            if self.dtype == "uml_sequence":
                f = self.edge_points.get(i, 0.5)
                if e["source"] == e["target"]:
                    st += f"exitX=1;exitY={f:.4f};entryX=1;entryY={f + 0.4 / max(len(self.edges), 1):.4f};edgeStyle=orthogonalEdgeStyle;"
                else:
                    st += f"exitX=0.5;exitY={f:.4f};exitDx=0;exitDy=0;entryX=0.5;entryY={f:.4f};entryDx=0;entryDy=0;"
                st += f"dgOrder={i};"
            st += f"dgType={e['type']};"
            geo = '<mxGeometry relative="1" as="geometry"/>'
            key = (e["source"], e["target"])
            route = self.routes.get(key)
            if route is None and (key[1], key[0]) in self.routes:
                c, pts = self.routes[(key[1], key[0])]
                route = (c, pts[::-1])
            if route and route[1]:
                ox, oy = self.abs_xy(route[0]) if route[0] else (0, 0)
                pts = "".join(f'<mxPoint x="{x + ox:.0f}" y="{y + oy:.0f}"/>' for x, y in route[1])
                geo = f'<mxGeometry relative="1" as="geometry"><Array as="points">{pts}</Array></mxGeometry>'
            cells.append(f'<mxCell id="e{i}" value={quoteattr(e.get("label") or "")} style={quoteattr(st)} '
                         f'edge="1" parent="1" source="{ids[e["source"]]}" target="{ids[e["target"]]}">'
                         f'{geo}</mxCell>')
        W = max([self.pos[n][0] + self.size[n][0] for n in self.children[None] if n in self.pos] + [800])
        H = max([self.pos[n][1] + self.size[n][1] for n in self.children[None] if n in self.pos] + [600])
        body = "\n        ".join(cells)
        return ('<mxfile host="app.diagrams.net" agent="DiagramGPT-jabriel" type="device">\n'
                '  <diagram id="d1" name="Page-1">\n'
                f'    <mxGraphModel grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" '
                f'fold="1" page="1" pageScale="1" pageWidth="{W + 80:.0f}" pageHeight="{H + 80:.0f}" '
                'math="0" shadow="0">\n'
                f'      <root>\n        {body}\n      </root>\n'
                '    </mxGraphModel>\n  </diagram>\n</mxfile>\n')


def render(inter, diagram_type):
    return Renderer(inter, diagram_type).xml()


_DROP = {"whiteSpace", "html", "aspect", "collapsible", "recursiveResize", "labelPosition", "verticalAlign",
         "verticalLabelPosition", "arcSize", "perimeter", "exitDx", "exitDy", "entryDx", "entryDy",
         "startSize", "endSize", "spacingLeft", "fontStyle", "align", "size", "width", "height"}


def compact(xml):
    """Shorter draw.io (fewer tokens) for few-shot examples of the direct-XML pipelines:
    keeps shapes, containment, geometry, dgType/dgOrder; drops cosmetic style keys and waypoints."""
    import re

    def style(m):
        keep = []
        for part in m.group(1).split(";"):
            k = part.split("=", 1)[0]
            if part and k not in _DROP:
                keep.append(part)
        return 'style="' + ";".join(keep) + ';"'
    xml = re.sub(r'style="([^"]*)"', style, xml)
    xml = re.sub(r'<mxGeometry relative="1" as="geometry"><Array as="points">.*?</Array></mxGeometry>',
                 '<mxGeometry relative="1" as="geometry"/>', xml)
    xml = re.sub(r'<mxfile [^>]*>', '<mxfile>', xml)
    xml = re.sub(r'<mxGraphModel [^>]*>', '<mxGraphModel>', xml)
    xml = re.sub(r'<diagram [^>]*>', '<diagram id="d1">', xml)
    return re.sub(r"\n\s+", "\n", xml)


if __name__ == "__main__":
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import inter as inter_mod
    ap = argparse.ArgumentParser()
    ap.add_argument("graph")
    ap.add_argument("--type", required=True)
    ap.add_argument("--lang", default="en")
    ap.add_argument("-o", "--out")
    a = ap.parse_args()
    g = json.loads(Path(a.graph).read_text(encoding="utf-8"))
    if "diagram_type" in g:
        g = inter_mod.from_key(g, a.lang)
    xml = render(g, a.type)
    if a.out:
        Path(a.out).write_text(xml, encoding="utf-8")
    else:
        print(xml)
