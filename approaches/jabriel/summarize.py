"""Summarise scored runs into comparison tables.

python approaches/jabriel/summarize.py [runs/<run_id> ...]     (default: every runs/jabriel-* folder)
Scores runs that have no scores.csv yet, then writes
  runs/summary_runs.csv     one row per run (means over all prompts)
  runs/summary_by_type.csv  one row per run x diagram type
and prints the per-run table.
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from score import score_run  # noqa: E402

METRICS = ["node_f1", "edge_f1", "valid_xml", "link_ok", "dgtype_ok", "cutoff"]


def diagram_type(task_id):
    for split in ("dev", "tasks"):
        f = ROOT / "data" / split / task_id / "task.json"
        if f.exists():
            return json.loads(f.read_text(encoding="utf-8"))["diagram_type"]
    return "?"


def load(run):
    sc = run / "scores.csv"
    rows = score_run(run)                      # always rescore: cheap and avoids stale files
    if rows:
        with sc.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    log = {}
    if (run / "log.jsonl").exists():
        for line in (run / "log.jsonl").read_text(encoding="utf-8").splitlines():
            if line.strip():
                j = json.loads(line)
                log[(j["task_id"], j["lang"])] = j
    meta = json.loads((run / "run.json").read_text(encoding="utf-8")) if (run / "run.json").exists() else {}
    for r in rows:
        j = log.get((r["task_id"], r["lang"]), {})
        r["seconds"] = j.get("seconds", 0)
        r["llm_calls"] = j.get("llm_calls", 0)
        r["eval_tokens"] = j.get("eval_tokens", 0)
        r["diagram_type"] = diagram_type(r["task_id"])
    # prompts that crashed have a log line but no .drawio: count them as zero
    scored = {(r["task_id"], r["lang"]) for r in rows}
    for (tid, lang), j in log.items():
        if (tid, lang) not in scored:
            rows.append({"task_id": tid, "lang": lang, **{m: 0 for m in METRICS}, "cutoff": 1,
                         "seconds": j.get("seconds", 0), "llm_calls": j.get("llm_calls", 0),
                         "eval_tokens": j.get("eval_tokens", 0), "diagram_type": diagram_type(tid)})
    return meta, rows


def agg(rows):
    n = len(rows)
    out = {"n": n}
    for k in METRICS + ["seconds", "llm_calls", "eval_tokens"]:
        out[k] = round(sum(float(r[k]) for r in rows) / n, 3) if n else 0
    return out


def main(argv):
    runs = [Path(a) for a in argv] or sorted((ROOT / "runs").glob("jabriel-*"))
    per_run, per_type = [], []
    for run in runs:
        meta, rows = load(run)
        if not rows:
            continue
        head = {"run_id": run.name, "model": meta.get("model"), "pipeline": meta.get("approach", "")[:2],
                "layout": meta.get("layout"), "temperature": meta.get("temperature"), "seed": meta.get("seed")}
        per_run.append({**head, **agg(rows)})
        by = defaultdict(list)
        for r in rows:
            by[r["diagram_type"]].append(r)
        for t, rs in sorted(by.items()):
            per_type.append({**head, "diagram_type": t, **agg(rs)})
    if not per_run:
        sys.exit("no scored runs found")
    for name, table in (("summary_runs.csv", per_run), ("summary_by_type.csv", per_type)):
        with (ROOT / "runs" / name).open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(table[0]))
            w.writeheader()
            w.writerows(table)
    print(f"{'run':46s} {'n':>3s} {'nodeF1':>6s} {'edgeF1':>6s} {'valid':>5s} {'dgT':>5s} {'cut':>5s} "
          f"{'sec':>6s} {'calls':>5s} {'outTok':>6s}")
    for r in per_run:
        print(f"{r['run_id'][:46]:46s} {r['n']:3d} {r['node_f1']:6.3f} {r['edge_f1']:6.3f} {r['valid_xml']:5.2f} "
              f"{r['dgtype_ok']:5.2f} {r['cutoff']:5.2f} {r['seconds']:6.0f} {r['llm_calls']:5.2f} {r['eval_tokens']:6.0f}")
    print(f"\nwritten runs/summary_runs.csv and runs/summary_by_type.csv")


if __name__ == "__main__":
    main(sys.argv[1:])
