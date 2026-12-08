#!/usr/bin/env python3
"""Build data/tasks/manifest.jsonl: one task per real reference diagram in data/sources.

A task = a reference diagram (file + view/diagram), its source and licence, and a prompt only where the source itself
provides the text: Mangler et al. 2023 (the process descriptions, copied unchanged) and Camunda BPMN for Research (the
exercise sheets, text extracted from the PDF with pdftotext -layout, unchanged). No prompt is written by us.

split: "test" = curated sources; "dev" = the large collected pools (EA ModelSet and Lindholmen GitHub models), only
models whose project carries an open licence.

Usage: python3 tools/make_tasks.py
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from xmlscore import archimate, bpmn, common, uml  # noqa: E402

S = ROOT / "data" / "sources"
OUT = ROOT / "data" / "tasks"
PROMPTS = OUT / "prompts"
OPEN = {"MIT", "MIT License", "Apache License 2.0", "Apache-2.0", "GNU General Public License v3.0", "GPL 3.0",
        "GPL-3.0", "GPL-2.0", "CC0-1.0", "Creative Commons Zero v1.0 Universal", "CC-BY-4.0", "WTFPL", "BSD", "LGPL",
        "AGPL-3.0", "GNU Affero General Public License v3.0", "Eclipse Public License 2.0", "EPL", "Unlicense",
        "CC-BY", "CC0", "ISC", "MPL-2.0"}


def rel(p):
    return str(Path(p).relative_to(ROOT))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", (s or "").lower()).strip("-")[:60] or "x"


def valid(language, path):
    sch = common.schema(language)
    return bool(sch.validate(common.parse(path))) if sch is not None else True


tasks, used = [], set()


def add(source, title, language, split, licence, references, g, prompts=None, extra=None):
    tid = f"{source.split('/')[-1]}-{slug(title)}"
    base, k = tid, 2
    while tid in used:
        tid, k = f"{base}-{k}", k + 1
    used.add(tid)
    t = {"id": tid, "language": language, "split": split, "source": source, "licence": licence, "title": title,
         "references": references, "prompts": prompts or {},
         "size": {"elements": len(g.nodes), "relationships": len(g.edges)}}
    t.update(extra or {})
    tasks.append(t)
    return tid


def prompt_file(tid, lang, text):
    PROMPTS.mkdir(parents=True, exist_ok=True)
    p = PROMPTS / f"{tid}.{lang}.md"
    p.write_text(text if text.endswith("\n") else text + "\n")
    return rel(p)


def main():
    # ---------------- BPMN
    for f in sorted((S / "bpmn/miwg/files/Reference").glob("*.bpmn")):
        g = bpmn.read(f)
        add("bpmn/miwg", f.stem, "bpmn", "test", "CC BY 3.0", [{"file": rel(f)}], g)
    for f in sorted((S / "bpmn/omg-bpmn-by-example/files").rglob("*.bpmn")):
        g = bpmn.read(f)
        if not g.extra["has_di"]:
            continue
        add("bpmn/omg-bpmn-by-example", f.stem, "bpmn", "test", "OMG (restricted)", [{"file": rel(f)}], g)
    for d in sorted(p for p in (S / "bpmn/mangler-2023/files/bpmn").iterdir() if p.is_dir()):
        graded = []
        for f in sorted(d.glob("*.bpmn2.xml")):
            qf = d / f.name.replace(".bpmn2.xml", ".quality.txt")
            if qf.exists():
                graded.append((float(qf.read_text().strip()), valid("bpmn", f), f))
        pool = [x for x in graded if x[1]] or graded  # prefer schema-valid models as references
        top = max(x[0] for x in pool)
        refs = [x[2] for x in pool if x[0] == top]
        g = bpmn.read(refs[0])
        text = (d.parent / f"{d.name}.txt").read_text()
        tid = add("bpmn/mangler-2023", d.name, "bpmn", "test", "CC BY 4.0", [{"file": rel(f)} for f in refs], g,
                  extra={"reference_grade": top, "references_schema_valid": all(valid("bpmn", f) for f in refs)})
        tasks[-1]["prompts"]["en"] = prompt_file(tid, "en", text)
    cam = S / "bpmn/camunda-bpmn-for-research/files/BPMN for Research"
    for lang, top in (("en", "English"), ("de", "German")):
        for ex in sorted(p for p in (cam / top).iterdir() if p.is_dir()):
            sols = sorted(next(ex.glob("03-*")).glob("*.bpmn"))
            pdf = next(next(ex.glob("01-*")).glob("*.pdf"))
            text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], capture_output=True, text=True,
                                  check=True).stdout
            g = bpmn.read(sols[0])
            tid = add("bpmn/camunda-bpmn-for-research", f"{ex.name}-{lang}", "bpmn", "test", "research purposes",
                      [{"file": rel(f)} for f in sols], g)
            tasks[-1]["prompts"][lang] = prompt_file(tid, lang, text)
    for f in sorted((S / "bpmn/pmmc-2015/files/dataset1/models").glob("*.bpmn")):
        add("bpmn/pmmc-2015", f.stem, "bpmn", "test", "not stated", [{"file": rel(f)}], bpmn.read(f))

    # ---------------- ArchiMate (3.x exchange files)
    curated = [("archimate/opengroup", S / "archimate/opengroup/files/reference-models/archisurance_3.1-revised.xml",
                "Open Group: ArchiSurance (CC BY-SA 3.0 per its copyright page)"),
               ("archimate/opengroup", S / "archimate/opengroup/files/reference-models/archimetal_3.1.xml",
                "Open Group (restricted)"),
               ("archimate/eira", S / "archimate/eira/files/EIRA_v5.0.0.xml", "ISA Product License"),
               ("archimate/gemma", S / "archimate/gemma/files/GEMMA release.xml", "EUPL")]
    for source, f, lic in curated:
        names = {v: n for v, n, _ in archimate.views(f)}
        prefix = f.stem.split("_")[0].split(" ")[0]
        for vid, g in archimate.read_views(f).items():
            if len(g.nodes) >= 2:
                add(source, f"{prefix}-{names.get(vid) or vid}", "archimate", "test", lic,
                    [{"file": rel(f), "view": vid}], g)
    meta = json.loads((S / "archimate/ea-modelset/files/dataset/dataset.json").read_text())["modelInfos"]
    lic_of = {m["id"]: m["license"] for m in meta}
    for d in sorted((S / "archimate/ea-modelset/files/dataset/processed-models").iterdir()):
        f = d / "model.xml"
        lic = lic_of.get(d.name) or lic_of.get("id-" + d.name) or ""
        if lic not in OPEN or not f.exists():
            continue
        try:
            names = {v: n for v, n, _ in archimate.views(f)}
            graphs = archimate.read_views(f)
        except Exception as e:  # noqa: BLE001
            print(f"skip {f}: {e}")
            continue
        for vid, g in graphs.items():
            if 3 <= len(g.nodes) <= 120:
                add("archimate/ea-modelset", f"{d.name[:8]}-{names.get(vid) or vid}", "archimate", "dev", lic,
                    [{"file": rel(f), "view": vid}], g)

    # ---------------- UML (Papyrus diagrams)
    for source, files, lic in [
            ("uml/pssm", [S / "uml/pssm/files/papyrus-moka/PSSM_TestSuite.notation"], "EPL 2.0"),
            ("uml/papyrus-uml-diagrams-org-examples",
             sorted((S / "uml/papyrus-uml-diagrams-org-examples/files/models").glob("*/*.notation")), "EPL 2.0"),
            ("uml/papyrus-projectmanagement",
             [S / "uml/papyrus-projectmanagement/files/ProjectManagement/ProjectManagement.notation"], "EPL 1.0")]:
        for nf in files:
            for did, g in uml.read_papyrus_all(nf).items():
                if len(g.nodes) >= 2:
                    name = g.extra.get("diagram") or did
                    title = name if source != "uml/papyrus-uml-diagrams-org-examples" else nf.stem
                    add(source, title, "uml", "test", lic, [{"notation": rel(nf), "diagram": did}], g,
                        extra={"diagram_type": g.extra.get("diagram_type")})
    lic_p = {(r["owner"], r["repo"]): r["license"]
             for r in json.loads((S / "uml/lindholmen/files/scan/project_licenses.json").read_text())}
    for nf in sorted((S / "uml/lindholmen/files/papyrus").rglob("*.notation")):
        owner, repo = nf.relative_to(S / "uml/lindholmen/files/papyrus").parts[:2]
        lic = lic_p.get((owner, repo), "none found")
        if lic not in OPEN:
            continue
        try:
            graphs = uml.read_papyrus_all(nf)
        except Exception as e:  # noqa: BLE001
            print(f"skip {nf}: {e}")
            continue
        for did, g in graphs.items():
            if len(g.nodes) >= 5 and len(g.edges) >= 3:
                add("uml/lindholmen", f"{owner}-{repo}-{g.extra.get('diagram') or did}", "uml", "dev", lic,
                    [{"notation": rel(nf), "diagram": did}], g, extra={"diagram_type": g.extra.get("diagram_type")})

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "manifest.jsonl").write_text("".join(json.dumps(t, ensure_ascii=False) + "\n" for t in tasks))
    from collections import Counter
    c = Counter((t["split"], t["language"], t["source"]) for t in tasks)
    for k, v in sorted(c.items()):
        print(f"{k[0]:5} {k[1]:10} {k[2]:40} {v}")
    print(len(tasks), "tasks;", sum(1 for t in tasks if t["prompts"]), "with a prompt from the source")


if __name__ == "__main__":
    main()
