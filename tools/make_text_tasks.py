#!/usr/bin/env python3
"""Build data/tasks/manifest.jsonl: one task per real text + real diagram pair.

Every prompt is a text people wrote about the process or system (not generated from the answer key), with one fixed
instruction line in front that names the notation and diagram kind. The English prompt is the source text unchanged;
the Indonesian prompt (data/tasks/prompts/<id>.id.md, when present) is a translation made by Claude and is marked as
such in the task ("prompt_origin").

Split:
- test: the text names >= 70% of the diagram's labelled elements under the strict rule in tools/text_coverage.py
- dev:  real pairs below that (useful for development, not for the leaderboard)
ArchiMate views come only from data/tasks/curation/archimate_views.json (texts read and accepted); UML diagrams mined
from open-source repositories only from data/sources/uml/uml-in-the-wild/selection.json.

Each task has a "category" (bpmn, archimate, uml-class, uml-usecase, uml-sequence, uml-activity, uml-component,
uml-deployment) and a "group" (the source model, used to spread samples; see tools/sample_round.py).

The previous element-list prompts are kept in data/tasks/template/ and are not scored.

Usage: python3 tools/make_text_tasks.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from text_coverage import coverage, labels, passes, words  # noqa: E402
from xmlscore import archimate, bpmn, plantuml  # noqa: E402

S = ROOT / "data" / "sources"
OUT = ROOT / "data" / "tasks"
PROMPTS = OUT / "prompts"

INSTRUCTION = {
    "en": {"bpmn": "Model the following as a BPMN 2.0 process diagram.",
           "archimate": "Model the following as an ArchiMate view.",
           "uml-class": "Model the following as a UML class diagram.",
           "uml-usecase": "Model the following as a UML use case diagram.",
           "uml-sequence": "Model the following as a UML sequence diagram.",
           "uml-activity": "Model the following as a UML activity diagram.",
           "uml-component": "Model the following as a UML component diagram.",
           "uml-deployment": "Model the following as a UML deployment diagram."},
    "id": {"bpmn": "Modelkan teks berikut sebagai diagram proses BPMN 2.0.",
           "archimate": "Modelkan teks berikut sebagai sebuah view ArchiMate.",
           "uml-class": "Modelkan teks berikut sebagai diagram kelas UML.",
           "uml-usecase": "Modelkan teks berikut sebagai diagram use case UML.",
           "uml-sequence": "Modelkan teks berikut sebagai diagram sekuens UML.",
           "uml-activity": "Modelkan teks berikut sebagai diagram aktivitas UML.",
           "uml-component": "Modelkan teks berikut sebagai diagram komponen UML.",
           "uml-deployment": "Modelkan teks berikut sebagai diagram deployment UML."},
}
ORIGIN = {"en": "fixed instruction line + the source's own text, unchanged",
          "id": "fixed instruction line + translation of the English text into Indonesian by Claude (AI): code "
                "identifiers, CamelCase names, product names and URLs kept; ordinary words, including element names "
                "written in the prose, translated; obvious typos of the source corrected"}


def rel(p):
    return str(Path(p).resolve().relative_to(ROOT))


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def read_text(p):
    return Path(p).read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n").strip()


tasks = []


def add(tid, category, language, source, licence, title, references, text, ref_graph, group, extra=None,
        force_split=None):
    kind = category[4:] if category.startswith("uml-") else None
    n, named, missed = coverage(labels(ref_graph, kind), text)
    cov = named / n if n else 0.0
    split = force_split or ("test" if passes(n, named) else "dev")
    PROMPTS.mkdir(parents=True, exist_ok=True)
    en = PROMPTS / f"{tid}.en.md"
    en.write_text(INSTRUCTION["en"][category] + "\n\n" + text + "\n", encoding="utf-8")
    prompts, origin = {"en": rel(en)}, {"en": ORIGIN["en"]}
    tr = PROMPTS / f"{tid}.id.md"
    if tr.exists():
        prompts["id"], origin["id"] = rel(tr), ORIGIN["id"]
    t = {"id": tid, "language": language, "category": category, "group": group, "split": split, "source": source,
         "licence": licence, "title": title, "references": references, "prompts": prompts, "prompt_origin": origin,
         "text_coverage": {"labelled": n, "named": named, "coverage": round(cov, 3), "missed": missed[:20],
                           "rule": "tools/text_coverage.py"},
         "size": {"elements": len(ref_graph.nodes), "relationships": len(ref_graph.edges)}}
    if extra:
        t.update(extra)
    tasks.append(t)


def prompt_note_ids(g, text):
    """Text annotations whose text is the prompt itself (pasted onto the diagram by its author)."""
    tw = set(words(text))
    out = []
    for i, n in g.nodes.items():
        if n["type"].startswith("textAnnotation") and n["label"]:
            w = set(words(n["label"]))
            if w and len(w & tw) / len(w) >= 0.9 and len(w) >= 0.5 * len(tw):
                out.append(i)
    return out


def main():
    # ---------------- BPMN
    template = [json.loads(x) for x in open(OUT / "template" / "manifest.jsonl")]
    for t in template:  # Mangler et al. 2023 and Camunda "BPMN for Research" (English texts)
        if "en-text" not in t["prompts"]:
            continue
        text = read_text(ROOT / t["prompts"]["en-text"])
        g = bpmn.read(ROOT / t["references"][0]["file"])
        extra = {k: t[k] for k in ("reference_grade", "references_schema_valid") if k in t}
        add(t["id"], "bpmn", "bpmn", t["source"], t["licence"], t["title"], t["references"], text, g,
            group=t["source"], extra=extra)
    vd = S / "bpmn/viadee-coherence/files/Experiment Data"
    for d in sorted(p for p in vd.iterdir() if p.is_dir()):
        if d.name in ("Dispatching", "Recourse"):  # same texts as the Camunda exercises above
            continue
        model = next(f for f in d.glob("*.bpmn") if not re.search(r"_v\d+\.bpmn$", f.name, re.I))
        text = read_text(next(d.glob("*.txt")))
        add(f"viadee-{slug(d.name)}", "bpmn", "bpmn", "bpmn/viadee-coherence", "GPL-3.0", d.name,
            [{"file": rel(model)}], text, bpmn.read(model), group="bpmn/viadee-coherence")
    pmo = S / "bpmn/pmo/files"
    for i, src in [(n, "PET-7 (Klievtsova et al. 2024) via PMo") for n in range(49, 55)] + [(55, "CCC19 via PMo")]:
        model = pmo / "variations/bpmn_original" / f"{i}.bpmn"
        text = read_text(pmo / "descriptions" / f"{i}.txt")
        g = bpmn.read(model)
        notes = prompt_note_ids(g, text)
        ref = {"file": rel(model)}
        if notes:
            ref["exclude"] = notes
            ref["exclude_reason"] = "text annotation holding the prompt text itself, pasted onto the diagram"
            g = g.__class__(g.language, {k: v for k, v in g.nodes.items() if k not in notes}, g.edges, g.nesting)
        add(f"pmo-{i}", "bpmn", "bpmn", "bpmn/pmo", "CC BY 4.0", f"PMo pair {i} ({src})", [ref], text, g,
            group="bpmn/pmo-pet" if i < 55 else "bpmn/pmo-ccc19")

    # ---------------- UML class diagrams: Golden UML ModelSet
    gold = S / "uml/golden-uml-modelset/files"
    for d in sorted(p for p in gold.iterdir() if p.is_dir()):
        puml = d / "plantuml.txt"
        try:
            g = plantuml.read(puml, "class")
        except plantuml.UnsupportedSyntax as e:
            print(f"skip golden {d.name}: {e}")
            continue
        add(f"golden-{slug(d.name)}", "uml-class", "uml", "uml/golden-uml-modelset", "CC BY 4.0", d.name,
            [{"plantuml": rel(puml), "kind": "class"}], read_text(d / "description.md"), g,
            group="uml/golden-uml-modelset")

    # ---------------- UML diagrams mined from open-source repositories (selected and read; see the selection file)
    sel = S / "uml/uml-in-the-wild/selection.json"
    if sel.exists():
        for it in json.load(open(sel))["selected"]:
            puml = S / "uml/uml-in-the-wild" / it["puml"]
            g = plantuml.read(puml, it["kind"])
            text = read_text(S / "uml/uml-in-the-wild" / it["text"])
            add(f"wild-{it['kind']}-{it['blob'][:10]}", f"uml-{it['kind']}", "uml", "uml/uml-in-the-wild",
                it["licence"], it["title"], [{"plantuml": rel(puml), "kind": it["kind"]}], text, g,
                group=it["repository"])

    # ---------------- ArchiMate views with their own documentation (curated)
    cur = json.load(open(OUT / "curation" / "archimate_views.json"))
    names = {}
    for v in cur["views"]:
        if not v["keep"]:
            continue
        f = ROOT / v["file"]
        if f not in names:
            from lxml import etree
            r = etree.parse(str(f)).getroot()
            nsu = etree.QName(r).namespace
            nm = r.find(f"{{{nsu}}}name")
            names[f] = (nm.text if nm is not None else f.parent.name).strip()
            docs = {}
            for vw in r.iter(f"{{{nsu}}}view"):
                dd = vw.find(f"{{{nsu}}}documentation")
                docs[vw.get("identifier")] = dd.text if dd is not None else ""
            names[(f, "docs")] = docs
        model = names[f]
        g = archimate.read(f, v["view"])
        text = names[(f, "docs")][v["view"]].replace("\r\n", "\n").strip()
        group = "EIRA" if model.startswith("EIRA") else model
        lic = "see data/sources/archimate/ea-modelset/files/dataset/dataset.json (per model)"
        add(f"archimate-{slug(model)[:20]}-{slug(v['view_name'])[:30]}", "archimate", "archimate",
            "archimate/ea-modelset", lic, f"{model}: {v['view_name']}", [{"file": rel(f), "view": v["view"]}],
            text, g, group=group, force_split="test")

    ids = [t["id"] for t in tasks]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        raise SystemExit(f"duplicate task ids: {sorted(dup)}")
    (OUT / "manifest.jsonl").write_text("".join(json.dumps(t, ensure_ascii=False) + "\n" for t in tasks),
                                        encoding="utf-8")
    from collections import Counter
    c = Counter((t["category"], t["split"]) for t in tasks)
    for k in sorted(c):
        print(f"{k[0]:15} {k[1]:5} {c[k]}")
    print(len(tasks), "tasks ->", rel(OUT / "manifest.jsonl"))


if __name__ == "__main__":
    main()
