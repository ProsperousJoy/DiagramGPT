"""Render every data/dev key (EN and ID) and check it with the benchmark tools.

For each: validate_drawio (XML, XSD, links, dgType, cutoff), drawio_to_graph equals the key
(types, labels, parents, edges, order), and a simple overlap count of sibling boxes.
Writes the files to approaches/jabriel/_render_test/ for visual inspection.
Usage: python approaches/jabriel/test_render.py
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "tools"))
import inter  # noqa: E402
from render import Renderer  # noqa: E402
from validate_drawio import validate  # noqa: E402
from drawio_to_graph import to_graph  # noqa: E402

OUT = HERE / "_render_test"
OUT.mkdir(exist_ok=True)


def signature(nodes, edges, label_of):
    lab = {n["id"]: (n["type"], label_of(n)) for n in nodes}
    ns = sorted((t, l, lab[n["parent"]] if n.get("parent") in lab else None)
                for n in nodes for t, l in [lab[n["id"]]])
    es = sorted((e["type"], lab[e["source"]], lab[e["target"]], e.get("label") or "", e.get("order"))
                for e in edges)
    return ns, es


def overlaps(r):
    """Count overlapping sibling vertex boxes (same parent)."""
    bad = 0
    for p, kids in r.children.items():
        boxes = [(r.pos[k], r.size[k]) for k in kids if k in r.pos and r.nodes[k]["type"] != "boundaryEvent"]
        for i in range(len(boxes)):
            (x1, y1), (w1, h1) = boxes[i]
            for (x2, y2), (w2, h2) in boxes[i + 1:]:
                if x1 < x2 + w2 and x2 < x1 + w1 and y1 < y2 + h2 and y2 < y1 + h1:
                    bad += 1
    return bad


fails = 0
for d in sorted(p for p in (ROOT / "data" / "dev").iterdir() if p.is_dir()):
    key = json.loads((d / "key.json").read_text(encoding="utf-8"))
    dt = key["diagram_type"]
    for lang in ("en", "id"):
        g = inter.from_key(key, lang)
        r = Renderer(g, dt)
        xml = r.xml()
        f = OUT / f"{d.name}.{lang}.drawio"
        f.write_text(xml, encoding="utf-8")
        v = validate(f, dt)
        probs = [k for k in ("parses", "xsd_valid", "link_integrity", "dgtype_ok") if not v[k]]
        if v["cutoff"]:
            probs.append("cutoff: " + "; ".join(v["cutoff_reasons"]))
        probs += v["xsd_errors"] + v["dgtype_problems"]
        back = to_graph(f, dt)
        want = signature(key["nodes"], key["edges"] if lang == "en" else
                         [{**e, "label": e.get("label_id") or ""} for e in key["edges"]],
                         lambda n: n.get("label") if lang == "en" else n.get("label_id") or "")
        got = signature(back["nodes"], back["edges"], lambda n: n["label"])
        if got != want:
            gn, ge = set(got[0]), set(got[1])
            wn, we = set(want[0]), set(want[1])
            probs.append(f"graph differs: nodes -{sorted(wn - gn)[:3]} +{sorted(gn - wn)[:3]} "
                         f"edges -{sorted(we - ge)[:3]} +{sorted(ge - we)[:3]}")
        ov = overlaps(r)
        if ov:
            probs.append(f"{ov} overlapping sibling boxes")
        fails += bool(probs)
        print(f"{'FAIL' if probs else 'ok  '} {d.name}.{lang}")
        for m in probs:
            print("     " + str(m)[:300])
print(f"\n{fails} failing; files in {OUT}")
sys.exit(1 if fails else 0)
