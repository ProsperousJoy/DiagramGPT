"""Tests of the XML scorer on real reference diagrams and controlled edits of them.

Run: DGPT_NO_EMBED=1 python3 -m pytest tools/tests -q   (or python3 tools/tests/test_xmlscore.py)
"""
import copy
import os
import sys
import tempfile
from pathlib import Path

os.environ.setdefault("DGPT_NO_EMBED", "1")
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from lxml import etree  # noqa: E402

from xmlscore import archimate, bpmn, match, uml  # noqa: E402
from xmlscore.score import score  # noqa: E402

A10 = ROOT / "data/sources/bpmn/miwg/files/Reference/A.1.0.bpmn"
ARCHI = ROOT / "data/sources/archimate/opengroup/files/reference-models/archisurance_3.1-revised.xml"
ATM = ROOT / "data/sources/uml/papyrus-uml-diagrams-org-examples/files/models/StateMachineDiagram_BankATM/StateMachineDiagram_BankATM"
M = "http://www.omg.org/spec/BPMN/20100524/MODEL"
DI = "http://www.omg.org/spec/BPMN/20100524/DI"


def write(tree, suffix):
    f = tempfile.NamedTemporaryFile(suffix=suffix, delete=False)
    tree.write(f.name, xml_declaration=True, encoding="UTF-8")
    return Path(f.name)


def bpmn_task(ref=A10):
    return {"id": "t", "language": "bpmn", "references": [{"file": str(ref)}]}


def test_bpmn_self():
    g = bpmn.read(A10)
    m = match.compare(g, g)
    assert (m["element_f1"], m["relation_f1"], m["layout_match"]) == (1.0, 1.0, 1.0)
    assert sorted(n["type"] for n in g.nodes.values()) == ["endEvent", "startEvent", "task", "task", "task"]


def test_bpmn_drop_task():
    """Remove 'Task 2' (its element, shape and the two flows touching it): 4 of 5 elements, 2 of 4 flows remain."""
    t = etree.parse(str(A10))
    r = t.getroot()
    task = next(e for e in r.iter(f"{{{M}}}task") if e.get("name") == "Task 2")
    tid = task.get("id")
    flows = [e for e in r.iter(f"{{{M}}}sequenceFlow") if tid in (e.get("sourceRef"), e.get("targetRef"))]
    gone = {tid} | {f.get("id") for f in flows}
    for e in [task] + flows + [x for x in r.iter(f"{{{DI}}}BPMNShape", f"{{{DI}}}BPMNEdge") if x.get("bpmnElement") in gone]:
        e.getparent().remove(e)
    row, det = score(write(t, ".bpmn"), bpmn_task())
    m = det["match"]
    assert (m["element_p"], m["element_r"]) == (1.0, 0.8)
    assert (m["relation_p"], m["relation_r"]) == (1.0, 0.5)
    assert det["readable"]["missed_elements"] == [["task", "Task 2"]]


def test_bpmn_full_score_of_reference():
    row, _ = score(A10, bpmn_task())
    assert row["valid"] == 1 and row["match"] == 1.0 and row["cutoff"] == 0 and row["syntax"] == 1.0


def test_bpmn_rule_start_event_incoming():
    """A sequence flow into the start event breaks 'A Start Event MUST NOT be a target for Sequence Flows' (p.244)."""
    t = etree.parse(str(A10))
    r = t.getroot()
    proc = next(r.iter(f"{{{M}}}process"))
    start = next(r.iter(f"{{{M}}}startEvent")).get("id")
    task = next(e for e in r.iter(f"{{{M}}}task")).get("id")
    etree.SubElement(proc, f"{{{M}}}sequenceFlow", id="back", sourceRef=task, targetRef=start)
    plane = next(r.iter(f"{{{DI}}}BPMNPlane"))
    edge = etree.SubElement(plane, f"{{{DI}}}BPMNEdge", id="back_di", bpmnElement="back")
    for x in ("300", "200"):
        etree.SubElement(edge, "{http://www.omg.org/spec/DD/20100524/DI}waypoint", x=x, y="350")
    row, det = score(write(t, ".bpmn"), bpmn_task())
    failed = {f["rule"] for f in det["syntax"]["failed"]}
    assert "start_no_incoming" in failed and row["syntax"] < 1.0
    assert det["match"]["relation_p"] == 0.8  # 4 of the output's 5 flows are in the reference


def test_truncated_output_is_cutoff():
    text = A10.read_text(encoding="ISO-8859-1")
    f = tempfile.NamedTemporaryFile(suffix=".bpmn", delete=False)
    f.write(text[: len(text) // 2].encode("ISO-8859-1"))
    f.close()
    row, _ = score(f.name, bpmn_task())
    assert row["cutoff"] == 1 and row["valid"] == 0 and row["match"] == 0.0


def test_archimate_self_and_relationship_rule():
    view = archimate.views(ARCHI)[0][0]
    g = archimate.read(ARCHI, view)
    m = match.compare(g, g)
    assert (m["element_f1"], m["relation_f1"], m["nesting_f1"], m["layout_match"]) == (1.0, 1.0, 1.0, 1.0)
    assert all(c["ok"] for c in archimate.rules(g))
    # Specialization between two different element types is not in the ArchiMate 3.2 table
    t = etree.parse(str(ARCHI))
    r = t.getroot()
    ns = "{http://www.opengroup.org/xsd/archimate/3.0/}"
    xsi = "{http://www.w3.org/2001/XMLSchema-instance}type"
    types = {e.get("identifier"): e.get(xsi) for e in r.iter(ns + "element")}
    rel = next(x for x in r.iter(ns + "relationship") if types.get(x.get("source")) != types.get(x.get("target"))
               and x.get("source") in types and x.get("target") in types)
    rel.set(xsi, "Specialization")
    g2 = archimate.read(write(t, ".xml"))
    bad = [c for c in archimate.rules(g2) if not c["ok"]]
    assert [c["element"] for c in bad] == [rel.get("identifier")]


def test_uml_papyrus_reference_against_its_own_model():
    nf = Path(str(ATM) + ".notation")
    did = uml.diagrams(nf)[0][0]
    task = {"id": "atm", "language": "uml", "references": [{"notation": str(nf), "diagram": did}]}
    row, det = score(Path(str(ATM) + ".uml"), task)
    assert row["relation_f1"] == 1.0 and row["element_f1"] == 1.0  # its one undrawn Comment is not a diagram metaclass
    assert det["readable"]["extra_elements"] == []
    assert row["syntax"] == 1.0


def test_uml_rule_final_state_outgoing():
    """A transition leaving a FinalState breaks UML.xmi FinalState-no_outgoing_transitions."""
    t = etree.parse(str(ATM) + ".uml")
    r = t.getroot()
    final = next(e for e in r.iter() if uml.metaclass(e) == "FinalState")
    other = next(e for e in r.iter() if uml.metaclass(e) == "State")
    region = final.getparent()
    xmi = next(k for k in final.attrib if k.endswith("}id"))
    tr = etree.SubElement(region, "transition")
    tr.set(xmi.replace("}id", "}type"), "uml:Transition")
    tr.set(xmi, "_illegal")
    tr.set("source", final.get(xmi))
    tr.set("target", other.get(xmi))
    g = uml.read_xmi(write(t, ".uml"))
    bad = {c["rule"] for c in uml.rules(g) if not c["ok"]}
    assert "FinalState-no_outgoing_transitions" in bad


def test_json_baseline_builder_round_trip():
    """The JSON baseline's builder, fed the reference's own content, writes a schema-valid file that matches it."""
    sys.path.insert(0, str(ROOT / "baselines"))
    import build
    for ref, language, view in ((A10, "bpmn", None), (ARCHI, "archimate", archimate.views(ARCHI)[0][0])):
        g = bpmn.read(ref) if language == "bpmn" else archimate.read(ref, view)
        parent = {c: p for p, c in g.nesting}
        d = {"elements": [{"id": i, "type": n["type"].split("|")[0], "details": n["type"].split("|")[1:],
                           "label": n["label"], "parent": parent.get(i)} for i, n in g.nodes.items()],
             "relationships": [{"id": e["id"], "type": e["type"].split("|")[0], "details": e["type"].split("|")[1:],
                                "source": e["source"], "target": e["target"], "label": e["label"]} for e in g.edges]}
        f = tempfile.NamedTemporaryFile(suffix=".xml", delete=False)
        f.write(build.build(language, d, "t").encode())
        f.close()
        task = {"id": "t", "language": language, "references": [{"file": str(ref), "view": view}]}
        row, _ = score(f.name, task)
        assert row["valid"] == 1 and row["element_f1"] == 1.0 and row["relation_f1"] == 1.0


PLANTUML = ROOT / "tools/tests/fixtures/plantuml"
# (file, kind, nodes, edges, nesting) counted by reading each file
PLANTUML_FIXTURES = [
    ("golden-BankAccount.puml", "class", 11, 5, 5),
    ("golden-StudentAppointment.puml", "class", 6, 4, 0),
    ("golden-AlphaInsurance.puml", "class", 23, 9, 13),
    ("golden-LabTracker.puml", "class", 58, 11, 43),
    ("wild-usecase-9eddc69748.puml", "usecase", 8, 8, 0),
    ("wild-usecase-e2fdb999c5.puml", "usecase", 6, 5, 0),
    ("wild-usecase-8d8df0a99e.puml", "usecase", 8, 5, 5),  # system boundary "Order" around 5 use cases
    ("wild-sequence-9bcf4f0615.puml", "sequence", 9, 12, 0),
    ("wild-sequence-9c609a1c4a.puml", "sequence", 6, 16, 0),
    ("wild-activity-0fbc7c5155.puml", "activity", 14, 16, 0),
    ("wild-activity-ab155f6c6f.puml", "activity", 21, 19, 17),
    ("wild-component-3a9553ca7c.puml", "component", 8, 5, 0),
    ("wild-component-9a88cc7d7c.puml", "component", 11, 15, 0),
    ("wild-deployment-4ac34574be.puml", "deployment", 7, 10, 0),
    ("wild-deployment-e32f19bd3b.puml", "deployment", 21, 14, 0),
]


def test_plantuml_fixtures_read():
    from xmlscore import plantuml
    for name, kind, n, e, nest in PLANTUML_FIXTURES:
        g = plantuml.read(PLANTUML / name, kind)
        assert (len(g.nodes), len(g.edges), len(g.nesting)) == (n, e, nest), name
        assert not [x for x in g.notes if "not read" in x], (name, g.notes)
        node_types, edge_types = plantuml.KINDS[kind]
        assert {x["type"] for x in g.nodes.values()} <= node_types, name
        assert {plantuml.base_type(x["type"]) for x in g.edges} <= {plantuml.base_type(t) for t in edge_types}, name


def test_bank_account_contents():
    """BankAccount, read by hand: 6 classes, 5 attributes, Customer --> Account, two subclasses of Account."""
    from xmlscore import plantuml
    g = plantuml.read(PLANTUML / "golden-BankAccount.puml", "class")
    classes = sorted(x["label"] for x in g.nodes.values() if x["type"] == "Class")
    assert classes == ["Account", "Bank", "Branch", "CheckingAccount", "Customer", "SavingsAccount"]
    label = {i: x["label"] for i, x in g.nodes.items()}
    gens = sorted((label[x["source"]], label[x["target"]]) for x in g.edges if x["type"] == "Generalization")
    assert gens == [("CheckingAccount", "Account"), ("SavingsAccount", "Account")]
    assert sum(1 for x in g.edges if x["type"] == "Association|aggregation=shared") == 1


def test_plantuml_round_trip_scores_one():
    """An XMI file that states exactly what a PlantUML reference states scores 1.0 against it, for every kind."""
    sys.path.insert(0, str(ROOT / "tools/tests"))
    import xmi_from_graph
    from xmlscore import plantuml
    for name, kind, *_ in PLANTUML_FIXTURES:
        g = plantuml.read(PLANTUML / name, kind)
        f = tempfile.NamedTemporaryFile(suffix=".uml", delete=False)
        f.close()
        xmi_from_graph.write(g, f.name)
        task = {"id": "t", "language": "uml", "references": [{"plantuml": str(PLANTUML / name), "kind": kind}]}
        row, _ = score(f.name, task)
        assert row["match"] == 1.0 and row["nesting_f1"] in (None, 1.0), (name, row)


def test_plantuml_missing_element_lowers_score():
    """Dropping one class (and its relationships) from the output lowers element and relation F1."""
    sys.path.insert(0, str(ROOT / "tools/tests"))
    import xmi_from_graph
    from xmlscore import plantuml
    g = plantuml.read(PLANTUML / "golden-BankAccount.puml", "class")
    drop = next(i for i, x in g.nodes.items() if x["label"] == "SavingsAccount")
    g.nodes.pop(drop)
    g.edges = [e for e in g.edges if drop not in (e["source"], e["target"])]
    f = tempfile.NamedTemporaryFile(suffix=".uml", delete=False)
    f.close()
    xmi_from_graph.write(g, f.name)
    task = {"id": "t", "language": "uml",
            "references": [{"plantuml": str(PLANTUML / "golden-BankAccount.puml"), "kind": "class"}]}
    row, _ = score(f.name, task)
    assert row["element_f1"] < 1.0 and row["relation_f1"] < 1.0


def test_reference_exclude():
    """A task can leave named reference elements out (e.g. a note that repeats the prompt)."""
    from xmlscore.score import reference_graphs
    g = bpmn.read(A10)
    some = next(iter(g.nodes))
    task = {"id": "t", "language": "bpmn", "references": [{"file": str(A10), "exclude": [some]}]}
    r = reference_graphs(task)[0]
    assert some not in r.nodes and len(r.nodes) == len(g.nodes) - 1


def test_json_builder_plantuml_round_trip():
    """The JSON baseline's builder, fed a PlantUML reference's own content, writes XMI that scores 1.0 against it."""
    sys.path.insert(0, str(ROOT / "baselines"))
    import build
    from xmlscore import plantuml
    for name, kind, *_ in PLANTUML_FIXTURES:
        g = plantuml.read(PLANTUML / name, kind)
        parent = {c: p for p, c in g.nesting}
        mc = lambda t: "Component" if t == "Subject" else t  # noqa: E731  (a subject is written as a Component)
        d = {"elements": [{"id": i, "type": mc(n["type"].split("|")[0]), "details": n["type"].split("|")[1:],
                           "label": n["label"], "parent": parent.get(i)} for i, n in g.nodes.items()],
             "relationships": [{"id": e["id"], "type": e["type"].split("|")[0], "details": e["type"].split("|")[1:],
                                "source": e["source"], "target": e["target"], "label": e["label"]} for e in g.edges]}
        f = tempfile.NamedTemporaryFile(suffix=".uml", delete=False)
        f.write(build.build("uml", d, "t").encode())
        f.close()
        task = {"id": "t", "language": "uml", "references": [{"plantuml": str(PLANTUML / name), "kind": kind}]}
        row, _ = score(f.name, task)
        assert row["match"] == 1.0 and row["nesting_f1"] in (None, 1.0), (name, row)


def test_uml_picture_text_for_every_kind():
    """The leaderboard's PlantUML text for a graph names every compared element (PlantUML itself is not needed)."""
    sys.path.insert(0, str(ROOT / "tools"))
    import uml_picture
    from xmlscore import plantuml
    from xmlscore.score import compact
    for name, kind, *_ in PLANTUML_FIXTURES:
        g = plantuml.read(PLANTUML / name, kind)
        text = uml_picture.to_plantuml(compact(g), kind)
        assert text.startswith("@startdot" if kind == "activity" else "@startuml"), name
        for n in g.nodes.values():
            if n["label"] and n["type"] != "ActivityPartition":
                assert uml_picture._q(n["label"]) in text, (name, n["label"])


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
