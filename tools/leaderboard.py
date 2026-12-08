#!/usr/bin/env python3
"""Leaderboard over all scored runs, one table per hardware profile (runs are compared only within a profile).

Reads runs/*/summary.<split>.json (written by run_all.py). Sorted by mean of node F1 and edge F1.
Runs that differ only in seed (same run.json except run_id/seed/temperature) are also averaged
into one "mean of seeds" row when there are 2 or more.

Usage: python3 tools/leaderboard.py [--split test|dev] [--runs DIR] [-o leaderboard.md]
"""
import argparse, json, statistics
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
METRICS = ["valid", "link_integrity", "cutoff", "node_f1", "edge_f1", "render", "layout"]


def fmt(v, m):
    return "-" if v is None else (f"{v:.1f}" if m == "layout" else f"{v:.3f}")


def collect(split, runs_dir):
    rows = []
    for f in sorted(Path(runs_dir).glob(f"*/summary.{split}.json")):
        s = json.loads(f.read_text())
        run = s.get("run", {})
        o = s["overall"]
        rows.append({"run_id": run.get("run_id", f.parent.name), "person": run.get("person", "?"),
                     "profile": run.get("profile", "?"), "model": run.get("model", "?"),
                     "approach": run.get("approach", "?"), "temperature": run.get("temperature"),
                     "seed": run.get("seed"), "n": o["n"], "failed": o["failed"], "sec": o.get("seconds"),
                     "branch": s.get("branch", ""), "scored_at": s.get("scored_at", ""),
                     "peak_mem_gb": run.get("peak_mem_gb"), "by_type": s.get("by_diagram_type", {}),
                     "by_lang": s.get("by_lang", {}),
                     "render_checked": s.get("render_checked", True), **{m: o[m] for m in METRICS},
                     "_group": json.dumps({k: v for k, v in run.items() if k not in ("run_id", "seed", "temperature",
                                                                                  "peak_mem_gb")}, sort_keys=True)})
    groups = defaultdict(list)
    for r in rows:
        if r["temperature"] not in (0, None):
            groups[r["_group"]].append(r)
    for g in groups.values():
        if len(g) >= 2:
            avg = dict(g[0])
            avg.update(run_id=g[0]["run_id"].rsplit("-", 1)[0] + f" (mean of {len(g)} seeds)", seed="*")
            for m in METRICS + ["sec"]:
                vals = [x[m] for x in g if x[m] is not None]
                avg[m] = statistics.mean(vals) if vals else None
            rows.append(avg)
    return sorted(rows, key=lambda r: -((r["node_f1"] or 0) + (r["edge_f1"] or 0)) / 2)


def build(split, runs_dir):
    rows = collect(split, runs_dir)
    lines = [f"# Leaderboard ({split} split)", "",
             "Compared only within a hardware profile. Sorted by (node F1 + edge F1) / 2. Cutoff: lower is better.", ""]
    for prof in sorted({r["profile"] for r in rows}):
        rs = [r for r in rows if r["profile"] == prof]
        lines += [f"## Profile: {prof}", "",
                  "| # | run | person | model | approach | n | failed | " + " | ".join(METRICS) + " | sec |",
                  "|" + "---|" * (len(METRICS) + 8)]
        for i, r in enumerate(rs, 1):
            lines.append(f"| {i} | {r['run_id']} | {r['person']} | {r['model']} | {r['approach']} | {r['n']} | "
                         f"{r['failed']} | " + " | ".join(fmt(r[m], m) if (m != 'render' or r['render_checked'])
                                                         else "n/c" for m in METRICS) + f" | {fmt(r['sec'], 'layout')} |")
        lines.append("")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="test", choices=["test", "dev"])
    ap.add_argument("--runs", default=str(ROOT / "runs"))
    ap.add_argument("-o", "--out")
    a = ap.parse_args(argv)
    text = build(a.split, a.runs)
    if a.out:
        Path(a.out).write_text(text)
    print(text)


if __name__ == "__main__":
    main()
