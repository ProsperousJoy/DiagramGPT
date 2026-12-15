#!/usr/bin/env python3
"""Leaderboard over all scored runs, one table per hardware profile (runs are compared only within a profile).

Reads runs/*/summary.<split>.json (written by run_all.py). Sorted by match (mean of element F1 and relationship F1).
Runs that differ only in seed are also averaged into one "mean of seeds" row when there are 2 or more.

Usage: python3 tools/leaderboard.py [--split test|dev] [--runs DIR] [-o leaderboard.md]
"""
import argparse
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from xmlscore.score import METRICS  # noqa: E402


def fmt(v):
    return "-" if v is None else f"{v:.3f}"


def collect(split, runs_dir):
    rows = []
    for f in sorted(Path(runs_dir).glob(f"*/summary.{split}.json")):
        s = json.loads(f.read_text())
        run, o = s.get("run", {}), s["overall"]
        rows.append({"run_id": run.get("run_id", f.parent.name), "person": run.get("person", "?"),
                     "profile": run.get("profile", "?"), "round": run.get("round", ""), "model": run.get("model", "?"),
                     "approach": run.get("approach", "?"), "temperature": run.get("temperature"),
                     "seed": run.get("seed"), "n": o.get("n", 0), "failed": o.get("failed", 0), "sec": o.get("seconds"),
                     "branch": s.get("branch", ""), "scored_at": s.get("scored_at", ""),
                     "by_language": s.get("by_language", {}), "by_source": s.get("by_source", {}),
                     "by_lang": s.get("by_lang", {}), **{m: o.get(m) for m in METRICS},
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
    return sorted(rows, key=lambda r: -(r["match"] or 0))


def build(split, runs_dir):
    rows = collect(split, runs_dir)
    lines = [f"# Leaderboard ({split} split)", "",
             "Each output is compared with the real reference diagram's XML. Runs are compared only within one table: "
             "the same benchmark round (the same randomly drawn tasks, data/tasks/rounds/) and the same hardware profile. "
             "Sorted by match (mean of element F1 and relationship F1). Cutoff: lower is better.", ""]
    for rnd, prof in sorted({(r["round"], r["profile"]) for r in rows}, reverse=True):
        rs = [r for r in rows if (r["round"], r["profile"]) == (rnd, prof)]
        lines += [f"## {rnd + ', p' if rnd else 'P'}rofile: {prof}", "",
                  "| # | run | person | model | approach | n | failed | " + " | ".join(METRICS) + " | sec |",
                  "|" + "---|" * (len(METRICS) + 8)]
        for i, r in enumerate(rs, 1):
            lines.append(f"| {i} | {r['run_id']} | {r['person']} | {r['model']} | {r['approach']} | {r['n']} | "
                         f"{r['failed']} | " + " | ".join(fmt(r[m]) for m in METRICS)
                         + f" | {'-' if r['sec'] is None else round(r['sec'], 1)} |")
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
