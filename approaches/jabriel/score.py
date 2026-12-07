"""Interim node/edge F1 against key.json (until the shared Day-2 harness exists).

Follows spec section 5 metric 4 as closely as possible without the embedding model:
- nodes: same type only, matched one-to-one by label similarity (normalised fuzzy ratio,
  greedy best-first, threshold SIM_MIN); empty labels match empty labels.
- edges: correct when type is equal and both endpoints map to the matched key nodes
  (direction matters).
The official harness also uses multilingual embeddings, so its scores can be somewhat higher.

score_graph(out_graph, key, lang) -> dict
python approaches/jabriel/score.py runs/<run_id>      (prints per-file and mean scores, writes scores.csv)
"""
import csv
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "tools"))

SIM_MIN = 0.6


def norm(s):
    s = re.sub(r"<[^>]+>", " ", s or "").lower()
    s = re.sub(r"[\"'`*_()\[\]{}:;,.!?«»]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def sim(a, b):
    a, b = norm(a), norm(b)
    if not a and not b:
        return 1.0
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a, b).ratio()


def f1(tp, n_out, n_key):
    p = tp / n_out if n_out else 0.0
    r = tp / n_key if n_key else 0.0
    return (2 * p * r / (p + r) if p + r else 0.0), p, r


def match_nodes(out_nodes, key_nodes, lab_key):
    cands = []
    for o in out_nodes:
        for k in key_nodes:
            if o["type"] == k["type"]:
                s = sim(o.get("label"), k.get(lab_key))
                if s >= SIM_MIN:
                    cands.append((s, o["id"], k["id"]))
    cands.sort(reverse=True)
    m, used = {}, set()
    for s, o, k in cands:
        if o not in m and k not in used:
            m[o] = k
            used.add(k)
    return m


def score_graph(out, key, lang="en"):
    lab_key = "label" if lang == "en" else "label_id"
    m = match_nodes(out["nodes"], key["nodes"], lab_key)
    # multiset: a sequence diagram may repeat the same (type, sender, receiver) message
    remaining = [(e["type"], e["source"], e["target"]) for e in key["edges"]]
    tp_e = 0
    for e in out["edges"]:
        t = (e["type"], m.get(e["source"]), m.get(e["target"]))
        if t in remaining:
            remaining.remove(t)
            tp_e += 1
    nf, npr, nr = f1(len(m), len(out["nodes"]), len(key["nodes"]))
    ef, ep, er = f1(tp_e, len(out["edges"]), len(key["edges"]))
    return {"node_f1": round(nf, 3), "node_p": round(npr, 3), "node_r": round(nr, 3),
            "edge_f1": round(ef, 3), "edge_p": round(ep, 3), "edge_r": round(er, 3)}


def score_file(path, task_dir, lang):
    from drawio_to_graph import to_graph
    from validate_drawio import validate
    key = json.loads((task_dir / "key.json").read_text(encoding="utf-8"))
    dt = key["diagram_type"]
    v = validate(path, dt)
    row = {"valid_xml": v["parses"] and v["xsd_valid"], "link_ok": v["link_integrity"],
           "dgtype_ok": v["dgtype_ok"], "cutoff": v["cutoff"]}
    if v["parses"]:
        row.update(score_graph(to_graph(path, dt), key, lang))
    else:
        row.update({k: 0.0 for k in ("node_f1", "node_p", "node_r", "edge_f1", "edge_p", "edge_r")})
    return row


def score_run(run_dir):
    run_dir = Path(run_dir)
    rows = []
    for f in sorted((run_dir / "out").glob("*.drawio")):
        tid, lang = f.name[:-len(".drawio")].rsplit(".", 1)
        task_dir = next((ROOT / "data" / s / tid for s in ("dev", "tasks") if (ROOT / "data" / s / tid).is_dir()), None)
        if task_dir is None:
            continue
        rows.append({"task_id": tid, "lang": lang, **score_file(f, task_dir, lang)})
    return rows


if __name__ == "__main__":
    rows = score_run(sys.argv[1])
    if not rows:
        sys.exit("no outputs found")
    out = Path(sys.argv[1]) / "scores.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(f"{r['task_id']:32s} {r['lang']}  node_f1={r['node_f1']:.2f} edge_f1={r['edge_f1']:.2f} "
              f"valid={r['valid_xml']} dgType={r['dgtype_ok']} cutoff={r['cutoff']}")
    n = len(rows)
    mean = lambda k: sum(float(r[k]) for r in rows) / n  # noqa: E731
    print(f"\n{n} files  node_f1={mean('node_f1'):.3f}  edge_f1={mean('edge_f1'):.3f}  "
          f"valid={mean('valid_xml'):.2f}  dgtype_ok={mean('dgtype_ok'):.2f}  cutoff={mean('cutoff'):.2f}")
    print(f"written {out}")
