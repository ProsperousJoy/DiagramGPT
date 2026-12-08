#!/usr/bin/env python3
"""Count the UML metaclasses that real Papyrus diagrams draw as shapes and as connectors.

Reads every .notation file under data/sources/uml and writes schema/rules/uml/drawn_metaclasses.json. The UML reader
counts an element of a model output as a diagram element when its metaclass is in these lists.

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
    d["note"] = ("Counted from the Papyrus .notation files under data/sources/uml by tools/build_uml_drawn.py: "
                 "metaclass of each element shown by a notation Shape/Node (shapes) or Connector/Edge (connectors).")
    out = ROOT / "schema" / "rules" / "uml" / "drawn_metaclasses.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(d, indent=2) + "\n")
    print(f"{d['files']} notation files; {len(d['shapes'])} shape metaclasses, {len(d['connectors'])} connector "
          f"metaclasses -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
