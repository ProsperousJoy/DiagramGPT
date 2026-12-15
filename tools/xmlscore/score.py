"""Score one model output against its task's reference diagram(s): every metric, read from the XML.

Metrics (0-1; cutoff: lower is better):
  valid          output parses and validates against the official XSD (UML: parses and contains UML elements)
  cutoff         output is truncated (XML ends early, or the model stopped on its length limit)
  element_f1     elements paired with the reference (same type, similar label)
  relation_f1    relationships paired (same type, both ends paired)
  nesting_f1     parent/child containment reproduced (None when neither diagram nests anything)
  layout_match   reference's left/right and above/below relations reproduced (None without reference positions)
  syntax         syntactic accuracy: official XSD + rules quoted from the specifications (None when no check applies)
  match          headline: mean of element_f1 and relation_f1
A task with several references (e.g. several solutions graded best by an expert) is scored against each and keeps
the best by match.
"""
import json
import statistics
from functools import lru_cache
from pathlib import Path

from lxml import etree

from . import archimate, bpmn, plantuml, uml
from .common import ROOT, Graph, parse, schema
from .match import compare
from .syntax import read, syntactic_accuracy

METRICS = ["valid", "cutoff", "element_f1", "relation_f1", "nesting_f1", "layout_match", "syntax", "match"]
TRUNCATION = ("Premature end of data", "EndTag: '</' not found", "Extra content at the end", "expected '>'",
              "Couldn't find end of Start Tag", "AttValue: ' expected", "Unescaped '<'", "chunk is not well balanced")


def _path(p):
    p = Path(p)
    return p if p.is_absolute() else ROOT / p


@lru_cache(maxsize=256)
def _bpmn(file):
    return bpmn.read(_path(file))


@lru_cache(maxsize=8)
def _archimate_views(file):
    return archimate.read_views(_path(file))  # every view of a file from one parse


@lru_cache(maxsize=8)
def _papyrus(notation):
    return uml.read_papyrus_all(_path(notation))  # every diagram of a .notation from one parse


@lru_cache(maxsize=256)
def _plantuml(file, kind):
    return plantuml.read(_path(file), kind)


def _without(g, ids):
    """A copy of g without the listed nodes (and the edges and nesting that touch them)."""
    if not ids:
        return g
    ids = set(ids)
    out = Graph(g.language, notes=list(g.notes), extra=dict(g.extra))
    out.nodes = {i: n for i, n in g.nodes.items() if i not in ids}
    out.edges = [e for e in g.edges if e["source"] not in ids and e["target"] not in ids and e["id"] not in ids]
    out.nesting = {(p, c) for p, c in g.nesting if p not in ids and c not in ids}
    out.notes.append(f"left out of the reference (see the task's 'exclude'): {sorted(ids)}")
    return out


def _ref(language, file, view=None, notation=None, diagram=None, plantuml_file=None, kind=None):
    if plantuml_file:
        return _plantuml(plantuml_file, kind)
    if language == "bpmn":
        return _bpmn(file)
    if language == "archimate":
        views = _archimate_views(file)
        if view not in views:
            raise KeyError(f"view {view} is not in {file}")
        return views[view]
    graphs = _papyrus(notation)
    if diagram not in graphs:
        raise KeyError(f"diagram {diagram} is not in {notation}")
    return graphs[diagram]


def reference_graphs(task):
    out = []
    for r in task["references"]:
        g = _ref(task["language"], r.get("file"), r.get("view"), r.get("notation"), r.get("diagram"),
                 r.get("plantuml"), r.get("kind"))
        out.append(_without(g, r.get("exclude")))
    return out


def plantuml_kind(task):
    """The PlantUML diagram kind of a task whose references are PlantUML, else None."""
    kinds = {r.get("kind") for r in task["references"] if r.get("plantuml")}
    if not kinds:
        return None
    if len(kinds) > 1:
        raise ValueError(f"task {task['id']} mixes PlantUML kinds {kinds}")
    return kinds.pop()


def _headline(m):
    vals = [v for v in (m.get("element_f1"), m.get("relation_f1")) if v is not None]
    return statistics.mean(vals) if vals else 0.0


def score(output_path, task, finish_reason=None, pair_by="type"):
    language = task["language"]
    row = {m: 0.0 for m in METRICS}
    row.update(exists=False, failed=False, fail_reason="", cutoff=0)
    detail = {}
    p = Path(output_path)
    if not p.exists():
        row.update(failed=True, fail_reason="missing output", cutoff=1)
        return row, detail
    row["exists"] = True
    try:
        tree = parse(p)
    except etree.XMLSyntaxError as e:
        msg = str(e)
        row["fail_reason"] = f"does not parse: {msg}"[:300]
        row["cutoff"] = int(any(t in msg for t in TRUNCATION) or finish_reason == "length")
        detail["parse_error"] = msg[:500]
        return row, detail
    row["cutoff"] = int(finish_reason == "length")
    s = schema(language)
    if s is not None:
        row["valid"] = int(s.validate(tree))
        detail["xsd_errors"] = [f"line {e.line}: {e.message}" for e in list(s.error_log)[:30]]
    else:
        row["valid"] = int(bool(uml.index([tree.getroot()])))
    try:
        g = read(language, p)
    except Exception as e:  # noqa: BLE001
        row["fail_reason"] = f"cannot read as {language}: {type(e).__name__}: {e}"[:300]
        return row, detail
    g_cmp = g
    kind = plantuml_kind(task)
    if kind:
        # compare only what this kind of PlantUML diagram can express; report what was left out of the output
        node_types, edge_types = plantuml.KINDS[kind]
        g_cmp = uml.read_xmi(p, shapes=node_types, connectors=edge_types, attributes=(kind == "class"))
        kept = set(g_cmp.nodes) | {e["id"] for e in g_cmp.edges}
        left = {}
        drawn_shapes = uml.load_drawn()[0]
        for i, el in g.extra.get("by_id", {}).items():
            mc = uml.metaclass(el)
            if i not in kept and (mc in drawn_shapes or mc in uml.EDGE_METACLASSES):
                left[mc] = left.get(mc, 0) + 1
        detail["filtered_out"] = dict(sorted(left.items()))
        detail["compared_types"] = {"nodes": sorted(node_types), "edges": sorted(edge_types)}
    best, best_ref, best_i = None, None, 0
    for k, ref in enumerate(reference_graphs(task)):
        m = compare(g_cmp, ref, pair_by)
        m["match"] = _headline(m)
        if best is None or m["match"] > best["match"]:
            best, best_ref, best_i = m, ref, k
    for k in ("element_f1", "relation_f1", "nesting_f1", "layout_match", "match"):
        row[k] = best[k]
    syn = syntactic_accuracy(language, p, g)
    row["syntax"] = syn["score"]
    detail.update(match={k: v for k, v in best.items()}, readable=readable(best, g_cmp, best_ref), syntax=syn,
                  reader_notes=g.notes[:50], reference=task["references"][best_i], output_graph=compact(g_cmp))
    return row, detail


def compact(g):
    """The drawn graph in a small form for the leaderboard's side-by-side view."""
    r = lambda b: [round(v, 1) for v in b] if b else None  # noqa: E731
    return {"nodes": {i: [n["type"], n["label"], r(n.get("bounds"))] for i, n in g.nodes.items()},
            "edges": [[e["id"], e["type"], e["source"], e["target"], e["label"]] for e in g.edges],
            "nesting": sorted([list(x) for x in g.nesting])}


def readable(m, out, ref):
    """What paired, what the output missed and what it added, with types and labels (for people, not for scoring)."""
    def n(g, i):
        x = g.nodes.get(i, {})
        return [x.get("type", "?"), x.get("label", "")]

    def e(g, i):
        x = next((y for y in g.edges if y["id"] == i), None)
        if x is None:
            return ["?", "", ""]
        def label(end):
            n = g.nodes.get(end)
            if n is None:
                return end
            return n["label"] or f"({n['type'].split('|')[0]})"
        return [x["type"], label(x["source"]), label(x["target"])]
    return {"paired": [[*n(ref, r), out.nodes[o]["label"]] for r, o in m["node_map"].items()],
            "missed_elements": [n(ref, i) for i in m["missed_elements"]],
            "extra_elements": [n(out, i) for i in m["extra_elements"]],
            "missed_relations": [e(ref, i) for i in m["missed_relations"]],
            "extra_relations": [e(out, i) for i in m["extra_relations"]]}


def round_task_ids(name):
    """Task ids of a benchmark round (data/tasks/rounds/<name>.json, drawn by tools/sample_round.py)."""
    f = ROOT / "data" / "tasks" / "rounds" / f"{name}.json"
    return json.loads(f.read_text())["tasks"]


def load_tasks(manifest=None):
    manifest = Path(manifest) if manifest else ROOT / "data" / "tasks" / "manifest.jsonl"
    return {t["id"]: t for t in (json.loads(l) for l in manifest.read_text().splitlines() if l.strip())}
