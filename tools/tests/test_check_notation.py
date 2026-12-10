#!/usr/bin/env python3
"""Run: python3 tools/tests/test_check_notation.py"""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from check_notation import check  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]


def mk(dt, nodes, edges):
    """nodes: (id,type[,label[,parent]]); edges: (type,src,tgt[,label[,order]])"""
    ns = [{"id": n[0], "type": n[1], "label": n[2] if len(n) > 2 else n[0],
           "parent": n[3] if len(n) > 3 else None} for n in nodes]
    es = [{"id": f"e{i}", "type": e[0], "source": e[1], "target": e[2],
           "label": e[3] if len(e) > 3 else "", "order": e[4] if len(e) > 4 else None}
          for i, e in enumerate(edges, 1)]
    return {"diagram_type": dt, "nodes": ns, "edges": es}


def ok(key):
    errs, _ = check(key)
    assert not errs, errs


def bad(key, needle):
    errs, _ = check(key)
    assert any(needle in e for e in errs), (needle, errs)


def warns(key, needle):
    _, w = check(key)
    assert any(needle in x for x in w), (needle, w)


def test_example_and_fixtures():
    ok(json.loads((ROOT / "spec/example-task/key.json").read_text()))
    for p in sorted((Path(__file__).parent / "fixtures").glob("*.json")):
        d = json.loads(p.read_text())
        errs, _ = check(d["key"])
        assert bool(errs) == (d["expect"] == "fail"), (p.name, errs)


def test_archimate():
    base = [("a", "BusinessActor"), ("b", "BusinessRole"), ("s", "BusinessService"),
            ("p", "BusinessProcess")]
    ok(mk("archimate", base, [("Assignment", "a", "b"), ("Serving", "s", "a"),
                              ("Assignment", "b", "p"), ("Realization", "p", "s")]))
    bad(mk("archimate", base, [("Assignment", "s", "a")]), "not allowed")
    bad(mk("archimate", [("a", "BusinessActor"), ("g", "Goal")], [("Triggering", "a", "g")]), "Triggering")
    ok(mk("archimate", [("j", "Grouping"), ("a", "BusinessActor")], [("Aggregation", "j", "a")]))


def bp(nodes, edges, dt="bpmn_basic"):
    return mk(dt, nodes, edges)


GOOD_BPMN = ([("s", "startEvent"), ("t", "task"), ("x", "exclusiveGateway"), ("u", "task"), ("v", "task"),
              ("m", "exclusiveGateway"), ("e", "endEvent")],
             [("sequenceFlow", "s", "t"), ("sequenceFlow", "t", "x"), ("sequenceFlow", "x", "u", "y"),
              ("sequenceFlow", "x", "v", "n"), ("sequenceFlow", "u", "m"), ("sequenceFlow", "v", "m"),
              ("sequenceFlow", "m", "e")])


def test_bpmn():
    ok(bp(*GOOD_BPMN))
    n, e = GOOD_BPMN
    bad(bp(n[:-1], e[:-1]), "no end event")
    bad(bp(n, e + [("sequenceFlow", "e", "t")]), "end event has outgoing")
    bad(bp(n, e + [("sequenceFlow", "t", "s")]), "start event has incoming")
    bad(bp(n + [("o", "task")], e), "no incoming")
    # pass-through gateway
    bad(bp([("s", "startEvent"), ("g", "exclusiveGateway"), ("e", "endEvent")],
           [("sequenceFlow", "s", "g"), ("sequenceFlow", "g", "e")]), "neither splits")
    warns(bp(n + [("i1", "intermediateEvent"), ("i2", "intermediateEvent")],
             e + [("sequenceFlow", "i1", "i2")]), "not reachable")
    # pools
    pools = [("P1", "pool"), ("L1", "lane", "L", "P1"), ("P2", "pool"),
             ("s", "startEvent", "s", "L1"), ("t", "task", "t", "L1"), ("e", "endEvent", "e", "L1"),
             ("s2", "messageStartEvent", "s2", "P2"), ("e2", "endEvent", "e2", "P2")]
    pe = [("sequenceFlow", "s", "t"), ("sequenceFlow", "t", "e"), ("sequenceFlow", "s2", "e2"),
          ("messageFlow", "t", "s2")]
    ok(bp(pools, pe, "bpmn_advanced"))
    bad(bp(pools, pe + [("sequenceFlow", "t", "s2")], "bpmn_advanced"), "crosses pools")
    bad(bp(pools, [x for x in pe if x[0] != "messageFlow"] + [("messageFlow", "s", "t")], "bpmn_advanced"),
        "same pool")
    bad(bp(pools, pe + [("sequenceFlow", "P1", "t")], "bpmn_advanced"), "cannot be a sequenceFlow endpoint")
    ok(bp(pools, [x for x in pe if x[0] != "messageFlow"] + [("messageFlow", "t", "P2")], "bpmn_advanced"))
    warns(bp(pools, pe, "bpmn_basic"), "should not contain pool")
    be = pools + [("b", "boundaryEvent", "b", "t"), ("e3", "endEvent", "e3", "L1")]
    ok(bp(be, pe + [("sequenceFlow", "b", "e3")], "bpmn_advanced"))
    bad(bp(pools + [("b", "boundaryEvent", "b", "L1")], pe, "bpmn_advanced"), "boundaryEvent parent")
    bad(bp(pools + [("b", "boundaryEvent", "b")], pe, "bpmn_advanced"), "boundaryEvent parent")
    # black-box pool: no children, messageFlow to the pool node, no start/end needed
    bb = pools[:1] + pools[1:2] + pools[3:6] + [("BB", "pool")]
    ok(bp(bb, pe[:2] + [("messageFlow", "t", "BB"), ("messageFlow", "BB", "s")], "bpmn_advanced"))


def test_class():
    cl = [("a", "class"), ("b", "class"), ("i", "interface"), ("j", "interface")]
    ok(mk("uml_class", cl, [("generalization", "a", "b"), ("realization", "a", "i"), ("generalization", "i", "j")]))
    bad(mk("uml_class", cl, [("generalization", "a", "b"), ("generalization", "b", "a")]), "cycle")
    bad(mk("uml_class", cl, [("realization", "a", "b")]), "interface")
    bad(mk("uml_class", cl, [("generalization", "a", "i")]), "generalization between")


def test_sequence():
    n = [("u", "actor"), ("s", "lifeline"), ("f", "fragmentAlt")]
    ok(mk("uml_sequence", n[:2], [("syncMessage", "u", "s", "x", 1), ("replyMessage", "s", "u", "y", 2)]))
    bad(mk("uml_sequence", n[:2], [("syncMessage", "u", "s", "x", 1), ("replyMessage", "s", "u", "y", 1)]), "duplicate")
    bad(mk("uml_sequence", n[:2], [("syncMessage", "u", "s", "x", 1), ("replyMessage", "s", "u", "y", 3)]), "1..n")
    bad(mk("uml_sequence", n, [("syncMessage", "u", "f", "x", 1)]), "actor/lifeline")
    bad(mk("uml_sequence", n[:2], [("syncMessage", "u", "s", "x")]), "order")


def test_activity():
    n = [("i", "initialNode"), ("a", "action"), ("d", "decision"), ("b", "action"), ("c", "action"),
         ("m", "merge"), ("f", "activityFinal")]
    e = [("controlFlow", "i", "a"), ("controlFlow", "a", "d"), ("controlFlow", "d", "b", "yes"),
         ("controlFlow", "d", "c", "no"), ("controlFlow", "b", "m"), ("controlFlow", "c", "m"),
         ("controlFlow", "m", "f")]
    ok(mk("uml_activity", n, e))
    e2 = [list(x) for x in e]
    e2[3][3] = ""
    bad(mk("uml_activity", n, [tuple(x) for x in e2]), "guard")
    bad(mk("uml_activity", n, e + [("controlFlow", "f", "a")]), "activityFinal has outgoing")
    warns(mk("uml_activity", n + [("i2", "initialNode")], e), "initialNodes")
    fj = [("i", "initialNode"), ("fk", "fork"), ("a", "action"), ("b", "action"), ("jn", "join"), ("f", "activityFinal")]
    fe = [("controlFlow", "i", "fk"), ("controlFlow", "fk", "a"), ("controlFlow", "fk", "b"),
          ("controlFlow", "a", "jn"), ("controlFlow", "b", "jn"), ("controlFlow", "jn", "f")]
    ok(mk("uml_activity", fj, fe))
    bad(mk("uml_activity", fj, fe[:2] + fe[3:]), "fork")
    bad(mk("uml_activity", fj, fe[:3] + fe[4:]), "join")


def test_usecase():
    n = [("u", "actor"), ("sb", "systemBoundary"), ("a", "useCase", "a", "sb"), ("b", "useCase", "b", "sb")]
    ok(mk("uml_usecase", n, [("association", "u", "a"), ("include", "a", "b"), ("extend", "b", "a")]))
    bad(mk("uml_usecase", n, [("association", "a", "u")]), "association must go")
    bad(mk("uml_usecase", n, [("include", "u", "a")]), "include must connect")
    bad(mk("uml_usecase", n[:1] + [("sb", "systemBoundary"), ("a", "useCase", "a", "sb"), ("u2", "actor", "u2", "sb")], []),
        "outside the systemBoundary")
    warns(mk("uml_usecase", [("a", "useCase")], []), "systemBoundary")


def test_state():
    n = [("i", "initialState"), ("s", "state"), ("f", "finalState")]
    e = [("transition", "i", "s"), ("transition", "s", "f")]
    ok(mk("uml_state", n, e))
    bad(mk("uml_state", n + [("i2", "initialState")], e), "2 initialState")
    bad(mk("uml_state", n, e + [("transition", "s", "i")]), "initialState has incoming")
    bad(mk("uml_state", n, e + [("transition", "f", "s")]), "finalState has outgoing")
    warns(mk("uml_state", n + [("z", "state")], e), "not reachable")
    comp = n + [("c", "compositeState"), ("ci", "initialState", "ci", "c"), ("cs", "state", "cs", "c")]
    ok(mk("uml_state", comp, e + [("transition", "s", "c"), ("transition", "ci", "cs")]))
    bad(mk("uml_state", n + [("c", "compositeState"), ("cs", "state", "cs", "c")], e), "initialState(s)")


def test_component():
    n = [("c1", "component"), ("c2", "component"), ("pi", "providedInterface"), ("ri", "requiredInterface")]
    ok(mk("uml_component", n, [("provides", "c1", "pi"), ("requires", "c2", "ri"), ("assembly", "c2", "c1")]))
    bad(mk("uml_component", n, [("provides", "pi", "c1")]), "provides must go")
    bad(mk("uml_component", n, [("requires", "c1", "pi")]), "requires must go")
    bad(mk("uml_component", n, [("assembly", "c1", "pi")]), "assembly must go")


if __name__ == "__main__":
    fails = 0
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn()
                print("pass", name)
            except AssertionError as ex:
                fails += 1
                print("FAIL", name, ex)
    sys.exit(1 if fails else 0)
