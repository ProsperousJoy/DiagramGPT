#!/usr/bin/env python3
"""Score one run folder: all 6 metrics for every task x language -> scores.csv, summary.json, report.md.

  runs/<run_id>/run.json, log.jsonl, out/<task_id>.<lang>.drawio   (spec section 3)

Usage: python3 tools/run_all.py runs/<run_id> [--split test|dev] [--no-render] [--tasks GLOB]
A missing output file scores 0 on everything. More than 5 LLM calls on a prompt = failure (all 0).
"""
import argparse, csv, fnmatch, json, re, statistics, sys, time
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_drawio import validate  # noqa: E402
from drawio_to_graph import to_graph  # noqa: E402
from score_graph import score  # noqa: E402
from layout_score import layout_score  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
MAX_CALLS = 5
METRICS = ["valid", "link_integrity", "cutoff", "node_f1", "edge_f1", "render", "layout"]
COLS = ["task_id", "lang", "diagram_type", "source", "difficulty", "exists", "failed", "fail_reason",
        *METRICS, "dgtype_ok", "node_p", "node_r", "edge_p", "edge_r", "n_out_nodes", "n_key_nodes",
        "seconds", "llm_calls", "finish_reason"]


def load_log(run):
    log = {}
    p = run / "log.jsonl"
    if p.exists():
        for line in p.read_text().splitlines():
            if line.strip():
                try:
                    d = json.loads(line)
                    log[(d.get("task_id"), d.get("lang"))] = d
                except json.JSONDecodeError:
                    pass
    return log


def _snippet(text, err):
    """A few lines of the output file around the first reported error line (or its tail)."""
    lines = text.splitlines()
    m = re.search(r"line (\d+)", err or "")
    n = int(m.group(1)) if m else len(lines)
    c = re.search(r"column (\d+)", err or "")
    lo = max(1, n - 3)
    out = []
    for i, l in enumerate(lines[lo - 1:n + 2], lo):
        # long one-line XML: show around the column, or the end of the line when no column is given
        a = 0 if i != n else max(0, int(c.group(1)) - 200) if c else max(0, len(l) - 300)
        out.append(("…" if a else "") + l[a:a + 300] + ("…" if len(l) > a + 300 else ""))
    return {"from": lo, "mark": n, "lines": out}


def score_one(task_dir, lang, out_file, log_entry, renderer, png_dir):
    task = json.loads((task_dir / "task.json").read_text())
    key = json.loads((task_dir / "key.json").read_text())
    dt = task["diagram_type"]
    row = {"task_id": task["id"], "lang": lang, "diagram_type": dt, "source": task["source"],
           "difficulty": task["difficulty"], "exists": out_file.exists(), "failed": False, "fail_reason": "",
           **{m: 0 for m in METRICS}, "dgtype_ok": 0,
           "seconds": log_entry.get("seconds"), "llm_calls": log_entry.get("llm_calls"),
           "finish_reason": log_entry.get("finish_reason")}
    # what each score is made of, for the leaderboard drill-down (details.<split>.json, not the CSV)
    det = row["_detail"] = {}
    if not out_file.exists():
        row.update(failed=True, fail_reason="missing output", cutoff=1)
        return row
    calls = log_entry.get("llm_calls")
    if isinstance(calls, (int, float)) and calls > MAX_CALLS:
        row.update(failed=True, fail_reason=f"{calls} LLM calls > {MAX_CALLS}")
        return row
    v = validate(out_file, dt)
    det["validate"] = {k: v[k] for k in ("parse_error", "xsd_errors", "compressed", "dangling", "dgtype_problems",
                                         "cutoff_reasons")}
    errs = v["xsd_errors"] or v["cutoff_reasons"]
    if errs:
        det["validate"]["snippet"] = _snippet(out_file.read_text(encoding="utf-8", errors="replace"), errs[0])
    row["valid"] = int(v["parses"] and v["xsd_valid"])
    row["link_integrity"] = int(v["parses"] and v["link_integrity"])
    row["dgtype_ok"] = int(v["dgtype_ok"])
    row["cutoff"] = int(v["cutoff"] or log_entry.get("finish_reason") == "length")
    if not v["parses"]:
        row["fail_reason"] = "does not parse"
        return row
    try:
        g = to_graph(out_file, dt)
        s = score(g, key, lang)
        det["graph"] = {"nodes": [{k: n[k] for k in ("id", "type", "label")} for n in g["nodes"]],
                        "edges": [{k: e[k] for k in ("id", "type", "source", "target", "label")} for e in g["edges"]]}
        det["node_map"], det["edge_map"] = s["node_map"], s["edge_map"]
        row.update({k: round(s[k], 4) for k in ("node_f1", "edge_f1", "node_p", "node_r", "edge_p", "edge_r")})
        row.update(n_out_nodes=s["n_out_nodes"], n_key_nodes=s["n_key_nodes"])
    except Exception as e:  # noqa: BLE001
        row["fail_reason"] = f"scoring error: {e}"[:200]
    states = None
    if renderer is not None:
        r = renderer.render(out_file, png_dir / (out_file.name + ".png"))
        row["render"] = int(r["nonblank"])
        if r["error"] or not r["nonblank"]:
            row["fail_reason"] = (row["fail_reason"] + "; " if row["fail_reason"] else "") + \
                f"render: {r['error'] or 'blank image'}"[:200]
        states = r.get("states")
        det["render"] = {"error": r["error"], "nonblank": r["nonblank"]}
    lay = layout_score(out_file, dt, states)
    row["layout"] = lay["layout"]
    det["layout"] = {k: lay.get(k) for k in ("pen", "counts", "error", "detail")}
    return row


def mean(xs):
    xs = [float(x) for x in xs if x is not None and x != ""]
    return round(statistics.mean(xs), 4) if xs else None


def summarize(rows):
    def agg(rs):
        d = {m: mean([r[m] for r in rs]) for m in METRICS}
        d["n"] = len(rs)
        d["failed"] = sum(1 for r in rs if r["failed"])
        d["seconds"] = mean([r["seconds"] for r in rs])
        return d
    out = {"overall": agg(rows)}
    for field in ("lang", "diagram_type", "source", "difficulty"):
        groups = defaultdict(list)
        for r in rows:
            groups[r[field]].append(r)
        out["by_" + field] = {k: agg(v) for k, v in sorted(groups.items())}
    return out


def fmt(v, m):
    if v is None:
        return "-"
    return f"{v:.1f}" if m == "layout" else f"{v:.3f}"


def report(run_json, summary, split):
    lines = [f"# Run `{run_json.get('run_id', '?')}` ({split} split)", "",
             f"person {run_json.get('person', '?')} | profile **{run_json.get('profile', '?')}** | "
             f"model `{run_json.get('model', '?')}` | approach: {run_json.get('approach', '?')} | "
             f"layout: {run_json.get('layout', '?')} | temp {run_json.get('temperature', '?')} seed {run_json.get('seed', '?')}",
             "", "Metrics are means over prompts (0-1, layout 0-100). Cutoff: lower is better.", ""]
    head = "| group | n | failed | " + " | ".join(METRICS) + " | sec |"
    sep = "|" + "---|" * (len(METRICS) + 4)

    def table(title, groups):
        lines.extend([f"## {title}", "", head, sep])
        for k, d in groups.items():
            lines.append(f"| {k} | {d['n']} | {d['failed']} | " + " | ".join(fmt(d[m], m) for m in METRICS)
                         + f" | {fmt(d['seconds'], 'layout')} |")
        lines.append("")
    table("Overall", {"all": summary["overall"]})
    for f in ("lang", "diagram_type", "source", "difficulty"):
        table("By " + f.replace("_", " "), summary["by_" + f])
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("--split", default="test", choices=["test", "dev"])
    ap.add_argument("--no-render", action="store_true")
    ap.add_argument("--tasks", default="*", help="glob on task id, e.g. 'fresh-*'")
    a = ap.parse_args(argv)
    run = Path(a.run)
    run_json = json.loads((run / "run.json").read_text()) if (run / "run.json").exists() else {}
    langs = run_json.get("langs", ["en", "id"])
    base = ROOT / ("data/tasks" if a.split == "test" else "data/dev")
    tasks = sorted(p for p in base.iterdir() if p.is_dir() and fnmatch.fnmatch(p.name, a.tasks))
    log = load_log(run)
    renderer = None
    if not a.no_render:
        from render import Renderer
        renderer = Renderer()
    png_dir = run / "png"
    rows, t0 = [], time.time()
    try:
        for i, td in enumerate(tasks):
            for lang in langs:
                rows.append(score_one(td, lang, run / "out" / f"{td.name}.{lang}.drawio",
                                      log.get((td.name, lang), {}), renderer, png_dir))
            if (i + 1) % 20 == 0:
                print(f"  {i + 1}/{len(tasks)} tasks scored ({time.time() - t0:.0f}s)", file=sys.stderr)
    finally:
        if renderer:
            renderer.close()
    with open(run / f"scores.{a.split}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    (run / f"details.{a.split}.json").write_text(json.dumps(
        {f"{r['task_id']}|{r['lang']}": r.get("_detail", {}) for r in rows}, ensure_ascii=False, separators=(",", ":")))
    summary = summarize(rows)
    summary["run"] = run_json
    summary["split"] = a.split
    summary["render_checked"] = renderer is not None
    (run / f"summary.{a.split}.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    (run / f"report.{a.split}.md").write_text(report(run_json, summary, a.split))
    o = summary["overall"]
    print(f"{run.name} [{a.split}] n={o['n']} failed={o['failed']} " +
          " ".join(f"{m}={fmt(o[m], m)}" for m in METRICS))
    print(f"wrote {run}/scores.{a.split}.csv, summary.{a.split}.json, report.{a.split}.md, details.{a.split}.json")


if __name__ == "__main__":
    sys.exit(main())
