#!/usr/bin/env python3
"""Notation checker for answer keys (key.json).

Usage: python3 tools/check_notation.py [task_dir ...]
Default: all of data/tasks/* and data/dev/*.  Exit 1 on any ERROR.
Library:  check(key: dict) -> (errors, warnings)   (lists of str)

ArchiMate rules use schema/archimate_relationships.json (ArchiMate 3.2
Appendix B relationship tables, full table incl. derived relationships).
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_ARCH = None

START = {"startEvent", "messageStartEvent", "timerStartEvent"}
END = {"endEvent", "messageEndEvent", "errorEndEvent", "terminateEndEvent"}
EVENTS = START | END | {"intermediateEvent", "messageIntermediateEvent",
                        "timerIntermediateEvent", "boundaryEvent"}
GATEWAYS = {"exclusiveGateway", "parallelGateway", "inclusiveGateway", "eventBasedGateway"}
ACTIVITIES = {"task", "userTask", "serviceTask", "manualTask", "sendTask", "receiveTask",
              "scriptTask", "businessRuleTask", "subProcess", "callActivity"}
NON_FLOW = {"pool", "lane", "dataObject", "dataStore"}


def archimate_table():
    global _ARCH
    if _ARCH is None:
        _ARCH = json.loads((ROOT / "schema" / "archimate_relationships.json").read_text())
    return _ARCH


class Ctx:
    def __init__(self, key):
        self.nodes = {n["id"]: n for n in key.get("nodes", []) if isinstance(n, dict) and "id" in n}
        self.edges = [e for e in key.get("edges", []) if isinstance(e, dict)]
        self.errors, self.warnings = [], []
        self.out = defaultdict(list)   # node id -> edges leaving
        self.inc = defaultdict(list)
        for e in self.edges:
            self.out[e.get("source")].append(e)
            self.inc[e.get("target")].append(e)

    def err(self, m): self.errors.append(m)
    def warn(self, m): self.warnings.append(m)

    def t(self, nid):
        n = self.nodes.get(nid)
        return n.get("type") if n else None

    def name(self, nid):
        n = self.nodes.get(nid)
        return f"{nid} ({n.get('type')} '{n.get('label', '')}')" if n else f"{nid} (missing)"

    def ename(self, e):
        return f"edge {e.get('id')} {e.get('type')} {e.get('source')}->{e.get('target')}"

    def ancestors(self, nid):
        seen, cur = [], self.nodes.get(nid, {}).get("parent")
        while cur is not None and cur in self.nodes and cur not in seen:
            seen.append(cur)
            cur = self.nodes[cur].get("parent")
        return seen

    def pool_of(self, nid):
        if self.t(nid) == "pool":
            return nid
        for a in self.ancestors(nid):
            if self.t(a) == "pool":
                return a
        return None

    def outs(self, nid, types=None):
        return [e for e in self.out.get(nid, []) if types is None or e.get("type") in types]

    def ins(self, nid, types=None):
        return [e for e in self.inc.get(nid, []) if types is None or e.get("type") in types]


# ---------------------------------------------------------------- ArchiMate
def check_archimate(c):
    tab = archimate_table()
    for e in c.edges:
        st, tt, et = c.t(e.get("source")), c.t(e.get("target")), e.get("type")
        if st is None or tt is None:
            continue  # dangling endpoints are another checker's job
        if st not in tab or tt not in tab.get(st, {}):
            c.err(f"{c.ename(e)}: unknown element type pair {st} -> {tt}")
        elif et not in tab[st][tt]:
            c.err(f"{c.ename(e)}: {et} not allowed from {st} to {tt} by ArchiMate 3.2 "
                  f"(allowed: {', '.join(tab[st][tt]) or 'none'})")


# --------------------------------------------------------------------- BPMN
def check_bpmn(c, basic):
    if basic:
        for n in c.nodes.values():
            if n.get("type") in ("pool", "lane"):
                c.warn(f"{c.name(n['id'])}: bpmn_basic should not contain pool/lane")
    # edge endpoint rules
    for e in c.edges:
        et, s, t = e.get("type"), e.get("source"), e.get("target")
        if et == "sequenceFlow":
            for x in (s, t):
                if c.t(x) in ("pool", "lane"):
                    c.err(f"{c.ename(e)}: {c.t(x)} {x} cannot be a sequenceFlow endpoint")
            if s in c.nodes and t in c.nodes and c.t(s) not in ("pool", "lane") \
                    and c.t(t) not in ("pool", "lane") and c.pool_of(s) != c.pool_of(t):
                c.err(f"{c.ename(e)}: sequenceFlow crosses pools ({c.pool_of(s)} -> {c.pool_of(t)})")
        elif et == "messageFlow":
            if s in c.nodes and t in c.nodes and c.pool_of(s) == c.pool_of(t):
                c.err(f"{c.ename(e)}: messageFlow endpoints are in the same pool ({c.pool_of(s)})")
    flow = [n for n in c.nodes.values() if n.get("type") not in NON_FLOW]
    # process scopes
    scopes = defaultdict(list)
    for n in flow:
        scopes[c.pool_of(n["id"])].append(n)
    has_pools = any(n.get("type") == "pool" for n in c.nodes.values())
    for scope, ns in scopes.items():
        label = f"pool {scope}" if scope else ("process outside any pool" if has_pools else "process")
        types = {n["type"] for n in ns}
        if not types & START:
            c.err(f"{label}: no start event")
        if not types & END:
            c.err(f"{label}: no end event")
    seq = ("sequenceFlow",)
    for n in flow:
        nid, ty = n["id"], n.get("type")
        ni, no = len(c.ins(nid, seq)), len(c.outs(nid, seq))
        if ty in START and ni:
            c.err(f"{c.name(nid)}: start event has incoming sequenceFlow")
        if ty in END and no:
            c.err(f"{c.name(nid)}: end event has outgoing sequenceFlow")
        if ty in ACTIVITIES:
            if ni < 1:
                c.err(f"{c.name(nid)}: no incoming sequenceFlow")
            if no < 1:
                c.err(f"{c.name(nid)}: no outgoing sequenceFlow")
        if ty in GATEWAYS:
            if ni < 1 or no < 1:
                c.err(f"{c.name(nid)}: gateway needs >=1 incoming and >=1 outgoing sequenceFlow")
            elif no < 2 and ni < 2:
                c.err(f"{c.name(nid)}: gateway neither splits (>=2 out) nor joins (>=2 in)")
        if ty in ("intermediateEvent", "messageIntermediateEvent", "timerIntermediateEvent"):
            if ni < 1 or no < 1:
                c.warn(f"{c.name(nid)}: intermediate event lacks incoming or outgoing sequenceFlow")
        if ty == "boundaryEvent":
            p = n.get("parent")
            if p is None or c.t(p) not in ACTIVITIES:
                c.err(f"{c.name(nid)}: boundaryEvent parent must be a task/subProcess id, is "
                      f"{c.name(p) if p else 'null'}")
            if ni:
                c.err(f"{c.name(nid)}: boundaryEvent has incoming sequenceFlow")
            if no < 1:
                c.warn(f"{c.name(nid)}: boundaryEvent has no outgoing sequenceFlow")
    # reachability
    seen, stack = set(), [n["id"] for n in flow if n.get("type") in START]
    seen.update(stack)
    while stack:
        x = stack.pop()
        nxt = [e.get("target") for e in c.outs(x, seq)]
        nxt += [n["id"] for n in flow if n.get("type") == "boundaryEvent" and n.get("parent") == x]
        nxt += [n["id"] for n in flow if n.get("parent") == x]  # sub-process contents (start events are roots anyway)
        for y in nxt:
            if y in c.nodes and y not in seen:
                seen.add(y)
                stack.append(y)
    for n in flow:
        if n["id"] not in seen:
            c.warn(f"{c.name(n['id'])}: not reachable from a start event")


# ---------------------------------------------------------------- UML class
def check_class(c):
    gen = defaultdict(list)
    for e in c.edges:
        et, s, t = e.get("type"), e.get("source"), e.get("target")
        st, tt = c.t(s), c.t(t)
        if et == "realization" and tt is not None and tt != "interface":
            c.err(f"{c.ename(e)}: realization target must be an interface, is {tt}")
        if et == "generalization" and st and tt:
            cls = {"class", "abstractClass"}
            if not ((st in cls and tt in cls) or (st == "interface" and tt == "interface")):
                c.err(f"{c.ename(e)}: generalization between {st} and {tt} "
                      "(both must be class/abstractClass or both interface)")
            gen[s].append(t)
    state = {}
    def dfs(x, path):
        state[x] = 1
        for y in gen.get(x, []):
            if state.get(y) == 1:
                c.err("generalization cycle: " + " -> ".join(path + [x, y]))
            elif y not in state:
                dfs(y, path + [x])
        state[x] = 2
    for x in list(gen):
        if x not in state:
            dfs(x, [])


# ------------------------------------------------------------- UML sequence
def check_sequence(c):
    orders = []
    for e in c.edges:
        o = e.get("order")
        if not isinstance(o, int) or isinstance(o, bool):
            c.err(f"{c.ename(e)}: missing/non-integer order ({o!r})")
        else:
            orders.append(o)
        for x in (e.get("source"), e.get("target")):
            if x in c.nodes and c.t(x) not in ("actor", "lifeline"):
                c.err(f"{c.ename(e)}: endpoint {c.name(x)} must be actor/lifeline")
    if orders:
        if len(set(orders)) != len(orders):
            dup = sorted({o for o in orders if orders.count(o) > 1})
            c.err(f"duplicate message order values: {dup}")
        if sorted(set(orders)) != list(range(1, len(set(orders)) + 1)):
            c.err(f"message order values must form 1..n, got {sorted(orders)}")


# ------------------------------------------------------------- UML activity
def check_activity(c):
    inits = [n for n in c.nodes.values() if n.get("type") == "initialNode"]
    if not inits:
        c.err("no initialNode")
    elif len(inits) > 1:
        c.warn(f"{len(inits)} initialNodes (expected exactly one)")
    flows = ("controlFlow", "objectFlow")
    for n in c.nodes.values():
        nid, ty = n["id"], n.get("type")
        ni, no = len(c.ins(nid)), len(c.outs(nid))
        if ty == "decision":
            if no < 2:
                c.err(f"{c.name(nid)}: decision needs >=2 outgoing flows, has {no}")
            for e in c.outs(nid, flows):
                if not str(e.get("label") or "").strip():
                    c.err(f"{c.ename(e)}: outgoing flow of a decision needs a guard label")
        elif ty == "fork" and not (ni == 1 and no >= 2):
            c.err(f"{c.name(nid)}: fork needs 1 incoming and >=2 outgoing (has {ni}/{no})")
        elif ty == "join" and not (ni >= 2 and no == 1):
            c.err(f"{c.name(nid)}: join needs >=2 incoming and 1 outgoing (has {ni}/{no})")
        elif ty == "activityFinal" and no:
            c.err(f"{c.name(nid)}: activityFinal has outgoing flow")


# ------------------------------------------------------------- UML use case
def check_usecase(c):
    for e in c.edges:
        et, s, t = e.get("type"), e.get("source"), e.get("target")
        st, tt = c.t(s), c.t(t)
        if st is None or tt is None:
            continue
        if et == "association" and not (st == "actor" and tt == "useCase"):
            c.err(f"{c.ename(e)}: association must go actor -> useCase, is {st} -> {tt}")
        if et in ("include", "extend") and not (st == "useCase" and tt == "useCase"):
            c.err(f"{c.ename(e)}: {et} must connect useCase -> useCase, is {st} -> {tt}")
    for n in c.nodes.values():
        if n.get("type") == "useCase":
            p = n.get("parent")
            if p is None or c.t(p) != "systemBoundary":
                c.warn(f"{c.name(n['id'])}: useCase is not inside a systemBoundary")
        if n.get("type") == "actor":
            if any(c.t(a) == "systemBoundary" for a in c.ancestors(n["id"])):
                c.err(f"{c.name(n['id'])}: actor must be outside the systemBoundary")


# ---------------------------------------------------------------- UML state
def check_state(c):
    regions = defaultdict(list)
    for n in c.nodes.values():
        regions[n.get("parent")].append(n)
    for region, ns in regions.items():
        if region is not None and c.t(region) != "compositeState":
            continue
        k = sum(1 for n in ns if n.get("type") == "initialState")
        if k != 1:
            c.err(f"region {region or '(top level)'}: {k} initialState(s), expected exactly 1")
    for n in c.nodes.values():
        if n.get("type") == "initialState" and c.ins(n["id"]):
            c.err(f"{c.name(n['id'])}: initialState has incoming transition")
        if n.get("type") == "finalState" and c.outs(n["id"]):
            c.err(f"{c.name(n['id'])}: finalState has outgoing transition")
    seen = [n["id"] for n in c.nodes.values() if n.get("type") == "initialState"]
    seen_set, stack = set(seen), list(seen)
    while stack:
        x = stack.pop()
        for y in [e.get("target") for e in c.outs(x)] + \
                 [n["id"] for n in c.nodes.values() if n.get("parent") == x and n.get("type") == "initialState"]:
            if y in c.nodes and y not in seen_set:
                seen_set.add(y)
                stack.append(y)
    for n in c.nodes.values():
        if n["id"] not in seen_set:
            c.warn(f"{c.name(n['id'])}: not reachable from the initialState")


# ------------------------------------------------------------ UML component
def check_component(c):
    want = {"provides": ("component", "providedInterface"),
            "requires": ("component", "requiredInterface"),
            "assembly": ("component", "component")}
    for e in c.edges:
        et = e.get("type")
        if et in want:
            st, tt = c.t(e.get("source")), c.t(e.get("target"))
            if st is None or tt is None:
                continue
            if (st, tt) != want[et]:
                c.err(f"{c.ename(e)}: {et} must go {want[et][0]} -> {want[et][1]}, is {st} -> {tt}")


def check(key):
    c = Ctx(key)
    dt = key.get("diagram_type")
    if dt == "archimate":
        check_archimate(c)
    elif dt in ("bpmn_basic", "bpmn_advanced"):
        check_bpmn(c, dt == "bpmn_basic")
    elif dt == "uml_class":
        check_class(c)
    elif dt == "uml_sequence":
        check_sequence(c)
    elif dt == "uml_activity":
        check_activity(c)
    elif dt == "uml_usecase":
        check_usecase(c)
    elif dt == "uml_state":
        check_state(c)
    elif dt == "uml_component":
        check_component(c)
    else:
        c.err(f"unknown diagram_type {dt!r}")
    return c.errors, c.warnings


def main(argv):
    if argv:
        dirs = [Path(a) for a in argv]
    else:
        dirs = []
        for sub in ("tasks", "dev"):
            d = ROOT / "data" / sub
            if d.is_dir():
                dirs += sorted(p for p in d.iterdir() if p.is_dir())
    bad = 0
    for d in dirs:
        kp = d / "key.json" if d.is_dir() else d
        try:
            key = json.loads(kp.read_text())
            errs, warns = check(key)
        except Exception as ex:  # unreadable key
            errs, warns = [f"cannot check: {ex}"], []
        print(f"{'FAIL' if errs else 'ok'}  {d.name if d.is_dir() else d}")
        for m in errs:
            print(f"  ERROR {m}")
        for m in warns:
            print(f"  WARN  {m}")
        bad += bool(errs)
    print(f"{len(dirs)} task(s), {bad} failing")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
