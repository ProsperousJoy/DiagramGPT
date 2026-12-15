#!/usr/bin/env python3
"""Score one run folder against the real reference diagrams -> scores.csv, summary.json, report.md, details.json.

  runs/<run_id>/run.json, log.jsonl
  runs/<run_id>/out/<task_id>.<lang>.<ext>   ext: .bpmn (BPMN 2.0 XML), .xml (ArchiMate exchange XML), .uml or .xmi (UML)

The tasks are data/tasks/manifest.jsonl. Prompt languages (run.json "langs", default ["en"]): "en" and "id" are the
template prompts every task has (scored against the reference they describe); "en-text" and "de-text" are the source
descriptions some tasks have (scored against all their references). Every task with a prompt in one of the run's
languages is part of the benchmark: a missing output scores 0 on everything. --all-tasks also
scores outputs for tasks without a prompt (e.g. your own prompts). More than 5 LLM calls on a prompt = failure (all 0).

Usage: python3 tools/run_all.py runs/<run_id> [--split test|dev] [--tasks GLOB] [--all-tasks]
"""
import argparse
import csv
import fnmatch
import json
import statistics
import sys
import time
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from xmlscore.score import METRICS, load_tasks, round_task_ids, score  # noqa: E402

MAX_CALLS = 5
EXT = {"bpmn": [".bpmn", ".xml"], "archimate": [".xml"], "uml": [".uml", ".xmi", ".xml"]}
COLS = ["task_id", "lang", "language", "source", "split", "exists", "failed", "fail_reason", *METRICS,
        "n_out_elements", "n_ref_elements", "seconds", "llm_calls", "finish_reason"]


def load_log(run):
    log = {}
    p = run / "log.jsonl"
    if p.exists():
        for line in p.read_text().splitlines():
            try:
                d = json.loads(line)
                log[(d.get("task_id"), d.get("lang"))] = d
            except json.JSONDecodeError:
                pass
    return log


def output_file(run, task, lang):
    for ext in EXT[task["language"]]:
        p = run / "out" / f"{task['id']}.{lang}{ext}"
        if p.exists():
            return p
    return run / "out" / f"{task['id']}.{lang}{EXT[task['language']][0]}"


def score_one(run, task, lang, log_entry):
    row = {"task_id": task["id"], "lang": lang, "language": task["language"], "source": task["source"],
           "split": task["split"], "seconds": log_entry.get("seconds"), "llm_calls": log_entry.get("llm_calls"),
           "finish_reason": log_entry.get("finish_reason")}
    calls = log_entry.get("llm_calls")
    if isinstance(calls, (int, float)) and calls > MAX_CALLS:
        row.update({m: 0.0 for m in METRICS}, exists=True, failed=True, fail_reason=f"{calls} LLM calls > {MAX_CALLS}")
        return row, {}
    # a template prompt ("en", "id") describes the first reference; a source text ("en-text", ...) any of them
    scored_task = task if lang.endswith("-text") else dict(task, references=task["references"][:1])
    r, detail = score(output_file(run, task, lang), scored_task, log_entry.get("finish_reason"))
    row.update(r)
    m = detail.get("match") or {}
    row.update(n_out_elements=m.get("n_out_elements"), n_ref_elements=m.get("n_ref_elements"))
    return row, detail


def mean(xs):
    xs = [float(x) for x in xs if x is not None and x != ""]
    return round(statistics.mean(xs), 4) if xs else None


def summarize(rows):
    def agg(rs):
        d = {m: mean([r[m] for r in rs]) for m in METRICS}
        d.update(n=len(rs), failed=sum(1 for r in rs if r["failed"]), seconds=mean([r["seconds"] for r in rs]))
        return d
    out = {"overall": agg(rows)}
    for field in ("lang", "language", "source"):
        groups = defaultdict(list)
        for r in rows:
            groups[r[field]].append(r)
        out["by_" + field] = {k: agg(v) for k, v in sorted(groups.items())}
    return out


def fmt(v):
    return "-" if v is None else f"{v:.3f}"


def report(run_json, summary, split):
    lines = [f"# Run `{run_json.get('run_id', '?')}` ({split} split)", "",
             f"person {run_json.get('person', '?')} | profile **{run_json.get('profile', '?')}** | model "
             f"`{run_json.get('model', '?')}` | approach: {run_json.get('approach', '?')}", "",
             "Scores compare each output with the real reference diagram's XML (0-1; cutoff: lower is better; "
             "match = mean of element F1 and relationship F1).", ""]
    head = "| group | n | failed | " + " | ".join(METRICS) + " | sec |"
    sep = "|" + "---|" * (len(METRICS) + 4)

    def table(title, groups):
        lines.extend([f"## {title}", "", head, sep])
        for k, d in groups.items():
            lines.append(f"| {k} | {d['n']} | {d['failed']} | " + " | ".join(fmt(d[m]) for m in METRICS)
                         + f" | {'-' if d['seconds'] is None else round(d['seconds'], 1)} |")
        lines.append("")
    table("Overall", {"all": summary["overall"]})
    for f in ("language", "source", "lang"):
        table("By " + f, summary["by_" + f])
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--split", default="test", choices=["test", "dev"])
    ap.add_argument("--tasks", default="*", help="glob on task id, e.g. 'miwg-*'")
    ap.add_argument("--all-tasks", action="store_true", help="also score outputs of tasks without a prompt")
    a = ap.parse_args(argv)
    run = Path(a.run)
    run_json = json.loads((run / "run.json").read_text()) if (run / "run.json").exists() else {}
    langs = run_json.get("langs", ["en"])
    tasks = [t for t in load_tasks().values() if t["split"] == a.split and fnmatch.fnmatch(t["id"], a.tasks)]
    if run_json.get("round"):  # a run of a benchmark round is scored on that round's tasks only
        in_round = set(round_task_ids(run_json["round"]))
        tasks = [t for t in tasks if t["id"] in in_round]
    log = load_log(run)
    rows, details, t0 = [], {}, time.time()
    for t in tasks:
        for lang in langs:
            has_prompt = lang in t["prompts"]
            if not has_prompt and not (a.all_tasks and output_file(run, t, lang).exists()):
                continue
            row, det = score_one(run, t, lang, log.get((t["id"], lang), {}))
            rows.append(row)
            details[f"{t['id']}|{lang}"] = det
    if not rows:
        print(f"{run.name} [{a.split}]: no tasks to score (no prompts for langs {langs}; use --all-tasks?)")
    with open(run / f"scores.{a.split}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    (run / f"details.{a.split}.json").write_text(json.dumps(details, ensure_ascii=False, default=str,
                                                            separators=(",", ":")))
    summary = summarize(rows) if rows else {"overall": {m: None for m in METRICS} | {"n": 0, "failed": 0, "seconds": None}}
    summary.update(run=run_json, split=a.split)
    (run / f"summary.{a.split}.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    (run / f"report.{a.split}.md").write_text(report(run_json, summary, a.split) if rows else "No tasks scored.\n")
    o = summary["overall"]
    print(f"{run.name} [{a.split}] n={o['n']} failed={o['failed']} " + " ".join(f"{m}={fmt(o[m])}" for m in METRICS)
          + f" ({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    sys.exit(main())
