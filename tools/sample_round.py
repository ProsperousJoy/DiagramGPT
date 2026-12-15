#!/usr/bin/env python3
"""Draw a benchmark round: a random sample of test tasks that every model in the round runs.

- 3 tasks per category (bpmn, archimate, uml-class, uml-usecase, uml-sequence, uml-activity, uml-component,
  uml-deployment), drawn at random from the test split.
- Spread across sources: within a category, tasks are drawn from different "group"s (source models) while
  there are groups left; only then can a group repeat.
- The seed is drawn from the operating system's random source unless --seed is given, and it is written into the
  round file together with the list of tasks, so anyone can check or redo the draw.

Writes data/tasks/rounds/<name>.json. Runs record the round in run.json; scoring then scores only the round's tasks.

Usage: python3 tools/sample_round.py [--name round-001] [--per-category 3] [--seed N]
"""
import argparse
import json
import random
import secrets
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TASKS = ROOT / "data" / "tasks"
CATEGORIES = ["bpmn", "archimate", "uml-class", "uml-usecase", "uml-sequence", "uml-activity", "uml-component",
              "uml-deployment"]


def draw(tasks, per, rng):
    picked = []
    by_group = defaultdict(list)
    for t in sorted(tasks, key=lambda t: t["id"]):
        by_group[t["group"]].append(t)
    groups = sorted(by_group)
    rng.shuffle(groups)
    while len(picked) < per and any(by_group.values()):
        for gname in groups:
            if len(picked) >= per:
                break
            if by_group[gname]:
                t = rng.choice(by_group[gname])
                by_group[gname].remove(t)
                picked.append(t)
    return picked


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name")
    ap.add_argument("--per-category", type=int, default=3)
    ap.add_argument("--seed", type=int)
    a = ap.parse_args()
    seed = a.seed if a.seed is not None else secrets.randbits(32)
    rng = random.Random(seed)
    tasks = [json.loads(x) for x in open(TASKS / "manifest.jsonl", encoding="utf-8")]
    test = [t for t in tasks if t["split"] == "test"]
    rounds = TASKS / "rounds"
    rounds.mkdir(exist_ok=True)
    name = a.name or f"round-{len(list(rounds.glob('round-*.json'))) + 1:03d}"
    out, short = [], {}
    for c in CATEGORIES:
        pool = [t for t in test if t["category"] == c]
        got = draw(pool, a.per_category, rng)
        short[c] = len(pool)
        out += [t["id"] for t in got]
        if len(got) < a.per_category:
            print(f"warning: {c}: only {len(pool)} test tasks, drew {len(got)}")
    doc = {"round": name, "seed": seed, "per_category": a.per_category,
           "drawn_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "rule": "tools/sample_round.py: random per category, spread across groups (source models)",
           "pool_sizes": short, "tasks": out}
    (rounds / f"{name}.json").write_text(json.dumps(doc, indent=1) + "\n")
    print(f"{name}: seed {seed}, {len(out)} tasks -> data/tasks/rounds/{name}.json")
    for i in out:
        print(" ", i)


if __name__ == "__main__":
    main()
