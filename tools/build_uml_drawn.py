#!/usr/bin/env python3
"""Count the UML metaclasses that real Papyrus diagrams draw as shapes and as connectors.

Reads every .notation file under data/sources/uml (with the .uml model of the same name) and writes
schema/rules/uml/drawn_metaclasses.json. The UML reader counts an element of a model output as a diagram element when
real diagrams draw most elements of its metaclass (median over models, each model one vote).

Usage: python3 tools/build_uml_drawn.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from xmlscore import uml  # noqa: E402


def main():
    files = sorted((ROOT / "data" / "sources" / "uml").rglob("*.notation"))
    d = uml.build_drawn(files)
    d["note"] = ("Counted by tools/build_uml_drawn.py from the Papyrus .notation files under data/sources/uml and the "
                 ".uml model next to each: per metaclass and model, the share of the model's elements the diagrams draw; a "
                 "metaclass is listed when the median share over the models containing it is at least one half.")
    out = ROOT / "schema" / "rules" / "uml" / "drawn_metaclasses.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(d, indent=2) + "\n")
    print(f"{d['files']} notation files; {len(d['shapes'])} shape metaclasses, {len(d['connectors'])} connector "
          f"metaclasses -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
