#!/usr/bin/env python3
"""Verify key.json files differ from a git ref ONLY by added/changed label_id fields.

Usage: python3 tools/check_keys_unchanged.py <git-ref> [glob]   e.g.  ... 448cc46 'data/tasks/fresh-*'
"""
import glob, json, subprocess, sys


def strip(obj):
    if isinstance(obj, dict):
        return {k: strip(v) for k, v in obj.items() if k != "label_id"}
    if isinstance(obj, list):
        return [strip(v) for v in obj]
    return obj


ref = sys.argv[1]
pattern = sys.argv[2] if len(sys.argv) > 2 else "data/*/*/key.json"
pattern = pattern if pattern.endswith("key.json") else pattern.rstrip("/") + "/key.json"
bad = 0
files = sorted(glob.glob(pattern))
for path in files:
    try:
        old = json.loads(subprocess.run(["git", "show", f"{ref}:{path}"], capture_output=True, check=True, text=True).stdout)
    except subprocess.CalledProcessError:
        print(f"new  {path}")
        continue
    if strip(old) != strip(json.load(open(path))):
        bad += 1
        print(f"CHANGED {path}")
print(f"{len(files)} keys checked, {bad} changed beyond label_id")
sys.exit(1 if bad else 0)
