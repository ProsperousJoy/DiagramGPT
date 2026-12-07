#!/usr/bin/env python3
"""Check that every labelled node of key.json is named verbatim in the prompt.

EN prompt must contain each node's `label`; ID prompt must contain each node's `label_id`.
Matching is case-insensitive and whitespace/punctuation-normalised.
Usage: python3 tools/check_coverage.py [data/tasks/<id> ...]
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def norm(s):
    s = re.sub(r"<[^>]+>", " ", s or "").lower()
    s = re.sub(r"[\"'`*_()\[\]{}:;,.!?]", " ", s)
    return re.sub(r"\s+", " ", s).strip()


ORIGINAL_TEXT_SOURCES = {"pet"}  # prompt is the original expert text; labels are annotations, not quotes


def check(task_dir: Path):
    key = json.loads((task_dir / "key.json").read_text())
    task = json.loads((task_dir / "task.json").read_text())
    if task.get("source") in ORIGINAL_TEXT_SOURCES:
        return {"skipped (original source text)": []}
    out = {}
    for lang, field in (("en", "label"), ("id", "label_id")):
        p = task_dir / f"prompt.{lang}.md"
        if not p.exists():
            out[lang] = None
            continue
        text = " " + norm(p.read_text()) + " "
        missing = []
        for n in key["nodes"]:
            lab = norm(n.get(field) or "")
            if lab and f" {lab} " not in text:
                missing.append(n.get(field))
        out[lang] = missing
    return out


def main(argv):
    dirs = [Path(a) for a in argv] or sorted(
        [p for base in ("data/tasks", "data/dev") for p in (ROOT / base).glob("*") if p.is_dir()])
    bad = 0
    for d in dirs:
        res = check(d)
        msgs = []
        for lang, missing in res.items():
            if lang.startswith("skipped"):
                msgs.append(lang)
            elif missing is None:
                msgs.append(f"{lang}: no prompt")
            elif missing:
                msgs.append(f"{lang}: missing {missing}")
        failing = any(m for m in res.values() if m)
        bad += failing
        print(("FAIL " if failing else "ok   ") + d.name + ("  " + " | ".join(msgs) if msgs else ""))
    print(f"\n{len(dirs)} tasks, {bad} with missing labels")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
