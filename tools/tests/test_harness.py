#!/usr/bin/env python3
"""Sanity tests for the scoring harness: perfect outputs score 1, damaged outputs lose the right amount.

Run: python3 tools/tests/test_harness.py      (no browser needed; layout uses file geometry)
"""
import copy, json, random, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from key_to_drawio import key_to_drawio  # noqa: E402
from drawio_to_graph import to_graph  # noqa: E402
from score_graph import score  # noqa: E402
from validate_drawio import validate  # noqa: E402
from layout_score import layout_score  # noqa: E402

TMP = Path(tempfile.mkdtemp())
FAILS = []


def load(task):
    d = ROOT / "data/tasks" / task
    if not d.exists():
        d = ROOT / "data/dev" / task
    return json.loads((d / "key.json").read_text())


def write(key, lang="en", name="t"):
    p = TMP / f"{name}.{lang}.drawio"
    p.write_text(key_to_drawio(key, lang))
    return p


def sc(out_key, key, lang="en"):
    return score(to_graph(write(out_key, lang), key["diagram_type"]), key, lang)


def check(name, cond, detail=""):
    print(("ok   " if cond else "FAIL ") + name + (f"   ({detail})" if detail else ""))
    if not cond:
        FAILS.append(name)


def main():
    key = load("fresh-puskesmas-bpmn_advanced")
    n, e = len(key["nodes"]), len(key["edges"])

    r = sc(key, key)
    check("perfect output: node F1 = edge F1 = 1", r["node_f1"] == 1 and r["edge_f1"] == 1)

    r = sc(key, key, "id")
    check("perfect Indonesian output scores 1", r["node_f1"] == 1 and r["edge_f1"] == 1)

    en_labels = copy.deepcopy(key)  # English labels in an Indonesian answer still match
    p = TMP / "mixed.id.drawio"
    p.write_text(key_to_drawio(en_labels, "en"))
    r = score(to_graph(p, key["diagram_type"]), key, "id")
    check("English labels on an Indonesian prompt still match", r["node_f1"] == 1, round(r["node_f1"], 3))

    half = copy.deepcopy(key)  # drop half the labelled leaf nodes (and their edges)
    drop = {x["id"] for x in half["nodes"] if x["type"] in ("task", "userTask", "serviceTask", "sendTask",
                                                            "receiveTask")}
    drop = set(sorted(drop)[: len(drop) // 2])
    half["nodes"] = [x for x in half["nodes"] if x["id"] not in drop]
    half["edges"] = [x for x in half["edges"] if x["source"] not in drop and x["target"] not in drop]
    r = sc(half, key)
    exp = (n - len(drop)) / n
    check("missing nodes: precision 1, recall = kept share", r["node_p"] == 1 and abs(r["node_r"] - exp) < 1e-9,
          f"recall {r['node_r']:.3f} vs {exp:.3f}")

    wrong = copy.deepcopy(key)  # every node typed as a plain task
    for x in wrong["nodes"]:
        if x["type"] not in ("pool", "lane"):
            x["type"] = "task" if x["type"] != "task" else "userTask"
    r = sc(wrong, key)
    pools = sum(1 for x in key["nodes"] if x["type"] in ("pool", "lane"))
    check("wrong types do not match", abs(r["node_r"] - pools / n) < 1e-9, f"recall {r['node_r']:.3f}")

    para = copy.deepcopy(key)  # light paraphrase: typos and case
    for x in para["nodes"]:
        if x.get("label"):
            x["label"] = x["label"].upper().replace("e", "")
    r = sc(para, key)
    check("typos/case: most nodes still match", r["node_r"] >= 0.8, round(r["node_r"], 3))

    junk = copy.deepcopy(key)  # unrelated labels
    for i, x in enumerate(junk["nodes"]):
        if x.get("label"):
            x["label"] = random.Random(i).choice(["Banana smoothie", "Quarterly tax", "Volcano", "Guitar solo"]) + f" {i}"
            x["label_id"] = None
    r = sc(junk, key)
    labelled = sum(1 for x in key["nodes"] if x.get("label"))
    check("unrelated labels do not match", r["node_r"] <= (n - labelled + 1) / n, round(r["node_r"], 3))

    cls = load("fresh-umkm-uml_class")
    rev = copy.deepcopy(cls)  # reverse every directed class edge (all nodes labelled)
    directed = [x for x in rev["edges"] if x["type"] != "association"]
    for x in directed:
        x["source"], x["target"] = x["target"], x["source"]
    r = sc(rev, cls)
    ce = len(cls["edges"])
    check("reversed generalization/composition edges do not match",
          abs(r["edge_r"] - (ce - len(directed)) / ce) < 1e-9, round(r["edge_r"], 3))

    cls = load("fresh-umkm-uml_class")  # association direction does not matter
    flip = copy.deepcopy(cls)
    for x in flip["edges"]:
        if x["type"] == "association":
            x["source"], x["target"] = x["target"], x["source"]
    r = sc(flip, cls)
    check("flipped associations still match", r["edge_f1"] == 1, round(r["edge_f1"], 3))

    swap = copy.deepcopy(key)  # extra junk nodes lower precision only
    for i in range(n):
        swap["nodes"].append({"id": f"x{i}", "type": "task", "label": f"Extra step {i}", "parent": None})
    r = sc(swap, key)
    check("extra nodes: recall 1, precision about 0.5", r["node_r"] == 1 and 0.4 < r["node_p"] < 0.6,
          f"p {r['node_p']:.3f}")

    # validator + layout on damaged files
    good = write(key, name="good")
    v = validate(good, key["diagram_type"])
    check("perfect file is valid", v["xsd_valid"] and v["link_integrity"] and not v["cutoff"])
    trunc = TMP / "trunc.en.drawio"
    trunc.write_text(good.read_text()[: len(good.read_text()) // 2])
    v = validate(trunc, key["diagram_type"])
    check("truncated file: invalid + cutoff", not v["parses"] and v["cutoff"])
    lay_good = layout_score(good, key["diagram_type"])["layout"]
    stacked = TMP / "stacked.en.drawio"
    import re
    stacked.write_text(re.sub(r'x="[-\d.]+" y="[-\d.]+"', 'x="10" y="10"', good.read_text()))
    lay_bad = layout_score(stacked, key["diagram_type"])["layout"]
    check("all boxes on top of each other scores far lower", lay_bad < lay_good - 20, f"{lay_good} -> {lay_bad}")

    print(f"\n{len(FAILS)} failing")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
