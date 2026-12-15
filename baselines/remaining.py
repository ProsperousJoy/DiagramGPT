#!/usr/bin/env python3
"""Print how many prompts of a control run are still without an output (used by .github/workflows/baseline.yml).

Usage: python3 baselines/remaining.py --split test --tasks '*' --langs en,id --model NAME --methods plain,json [--shard i/n]
Run ids follow run_baseline.py: control-<model>-<method>-greedy.
"""
import argparse
import fnmatch
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXT = {"bpmn": ".bpmn", "archimate": ".xml", "uml": ".uml"}

ap = argparse.ArgumentParser()
ap.add_argument("--split", default="test")
ap.add_argument("--tasks", default="*")
ap.add_argument("--langs", default="en,id")
ap.add_argument("--model", required=True)
ap.add_argument("--methods", required=True)
ap.add_argument("--shard", default="0/1")
ap.add_argument("--round", help="count the tasks of data/tasks/rounds/<ROUND>.json (run ids then end in -<ROUND>)")
a = ap.parse_args()
si, sn = (int(x) for x in a.shard.split("/"))
tasks = [t for t in map(json.loads, open(ROOT / "data/tasks/manifest.jsonl"))
         if t["split"] == a.split and fnmatch.fnmatch(t["id"], a.tasks)]
if a.round:
    order = json.loads((ROOT / "data/tasks/rounds" / f"{a.round}.json").read_text())["tasks"]
    by_id = {t["id"]: t for t in map(json.loads, open(ROOT / "data/tasks/manifest.jsonl"))}
    tasks = [by_id[i] for i in order]
tasks = [t for k, t in enumerate(tasks) if k % sn == si]
left = 0
for m in a.methods.split(","):
    rid = f"control-{a.model.replace('/', '_').replace(':', '_')}-{m}-greedy" + (f"-{a.round}" if a.round else "")
    out = ROOT / "runs" / rid / "out"
    for t in tasks:
        for lang in a.langs.split(","):
            if lang in t["prompts"] and not (out / f"{t['id']}.{lang}{EXT[t['language']]}").exists():
                left += 1
print(left)
