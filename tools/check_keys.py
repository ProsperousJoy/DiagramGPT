#!/usr/bin/env python3
"""Validate task folders: task.json + key.json against spec/BENCHMARK_SPEC.md and schema/vocab.yaml.

Usage: python3 tools/check_keys.py [data/tasks/<id> ...]   (default: every task in data/tasks and data/dev)
Exit code 1 if any task has errors.
"""
import json, re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
VOCAB = yaml.safe_load((ROOT / "schema/vocab.yaml").read_text())
SOURCES = {"fresh", "pet", "miwg", "archisurance", "uml_public", "dev"}
ID_RE = re.compile(r"^[a-z0-9_-]+$")


def difficulty(n):
    return "S" if n <= 10 else "M" if n <= 25 else "L"


def check(task_dir: Path):
    errs, warns = [], []
    tid = task_dir.name
    if not ID_RE.match(tid):
        errs.append(f"bad task id '{tid}'")
    try:
        task = json.loads((task_dir / "task.json").read_text())
        key = json.loads((task_dir / "key.json").read_text())
    except Exception as e:  # noqa: BLE001
        return [f"cannot read task.json/key.json: {e}"], warns
    dt = task.get("diagram_type")
    if dt not in VOCAB:
        return [f"unknown diagram_type '{dt}'"], warns
    if key.get("diagram_type") != dt:
        errs.append("key.diagram_type != task.diagram_type")
    if task.get("id") != tid:
        errs.append(f"task.id '{task.get('id')}' != folder name")
    if task.get("source") not in SOURCES:
        errs.append(f"bad source '{task.get('source')}'")
    for f in ("origin", "license", "difficulty"):
        if not task.get(f):
            errs.append(f"task.json missing '{f}'")
    v = VOCAB[dt]
    nodes, edges = key.get("nodes", []), key.get("edges", [])
    if not nodes:
        errs.append("no nodes")
    ids = [n.get("id") for n in nodes] + [e.get("id") for e in edges]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        errs.append(f"duplicate ids {sorted(dup)}")
    node_ids = {n.get("id") for n in nodes}
    for n in nodes:
        if n.get("type") not in v["nodes"]:
            errs.append(f"node {n.get('id')}: type '{n.get('type')}' not allowed for {dt}")
        if not str(n.get("label", "")).strip() and not str(n.get("type", "")).endswith("Event") and n.get("type") not in (
                "startEvent", "endEvent", "initialNode", "activityFinal", "flowFinal", "initialState",
                "finalState", "fork", "join", "merge", "decision", "choice", "junction", "Junction",
                "exclusiveGateway", "parallelGateway", "inclusiveGateway", "eventBasedGateway", "history"):
            errs.append(f"node {n.get('id')}: empty label")
        if n.get("parent") is not None and n["parent"] not in node_ids:
            errs.append(f"node {n.get('id')}: parent '{n['parent']}' missing")
        if "label_id" not in n:
            warns.append(f"node {n.get('id')}: no label_id yet")
    for fld in ("label", "label_id"):
        seen = {}
        for n in nodes:
            lab = str(n.get(fld) or "").strip().lower()
            if lab and (n.get("type"), lab) in seen:
                errs.append(f"nodes {seen[(n.get('type'), lab)]} and {n.get('id')} share type and {fld} '{lab}'")
            seen[(n.get("type"), lab)] = n.get("id")
    for e in edges:
        if e.get("type") not in v["edges"]:
            errs.append(f"edge {e.get('id')}: type '{e.get('type')}' not allowed for {dt}")
        for end in ("source", "target"):
            if e.get(end) not in node_ids:
                errs.append(f"edge {e.get('id')}: {end} '{e.get(end)}' missing")
        if dt == "uml_sequence" and not isinstance(e.get("order"), int):
            errs.append(f"edge {e.get('id')}: sequence message needs integer 'order'")
    if task.get("difficulty") and task["difficulty"] != difficulty(len(nodes)):
        errs.append(f"difficulty {task['difficulty']} but {len(nodes)} nodes -> {difficulty(len(nodes))}")
    for lang in ("en", "id"):
        if not (task_dir / f"prompt.{lang}.md").exists():
            warns.append(f"no prompt.{lang}.md yet")
    return errs, warns


def main(argv):
    dirs = [Path(a) for a in argv] or sorted(
        [p for base in ("data/tasks", "data/dev") for p in (ROOT / base).glob("*") if p.is_dir()])
    bad = 0
    for d in dirs:
        errs, warns = check(d)
        status = "FAIL" if errs else "ok  "
        bad += bool(errs)
        print(f"{status} {d.name}" + (f"  ({len(warns)} warnings)" if warns else ""))
        for m in errs:
            print(f"     ERROR {m}")
        if "-v" in sys.argv:
            for m in warns:
                print(f"     warn  {m}")
    print(f"\n{len(dirs)} tasks, {bad} failing")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main([a for a in sys.argv[1:] if a != "-v"]))
