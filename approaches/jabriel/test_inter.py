"""Round-trip test of the intermediate format on data/dev keys (EN and ID).

key -> from_key -> JSON Schema + validate -> to_key -> same graph as key, and check_notation passes.
Usage: python approaches/jabriel/test_inter.py   (needs: pip install jsonschema)
"""
import json
import sys
from pathlib import Path

import jsonschema

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "tools"))
import inter  # noqa: E402
from check_notation import check  # noqa: E402


def comparable(key, lang):
    f = "label" if lang == "en" else "label_id"
    nodes = sorted((n["id"], n["type"], n.get(f) or "", n.get("parent")) for n in key["nodes"])
    edges = sorted((e["type"], e["source"], e["target"], e.get(f) or "", e.get("order"))
                   for e in key["edges"])
    return nodes, edges


bad = 0
dirs = sorted(p for p in (ROOT / "data" / "dev").iterdir() if p.is_dir())
for d in dirs:
    key = json.loads((d / "key.json").read_text(encoding="utf-8"))
    dt = key["diagram_type"]
    problems = []
    for lang in ("en", "id"):
        g = inter.from_key(key, lang)
        try:
            jsonschema.validate(g, inter.json_schema(dt))
        except jsonschema.ValidationError as ex:
            problems.append(f"{lang} schema: {ex.message}")
        problems += [f"{lang} validate: {m}" for m in inter.validate(g, dt)]
        back = inter.to_key(g, dt)
        if comparable(back, "en") != comparable(key, lang):
            problems.append(f"{lang}: round-trip graph differs from key")
        errs, _ = check(back)
        problems += [f"{lang} notation: {m}" for m in errs]
    tokens = len(json.dumps(inter.from_key(key), ensure_ascii=False)) // 4
    print(f"{'FAIL' if problems else 'ok  '} {d.name:32s} ~{tokens} tokens")
    for m in problems:
        print("     " + m)
    bad += bool(problems)
print(f"\n{len(dirs)} dev keys, {bad} failing")
sys.exit(1 if bad else 0)
