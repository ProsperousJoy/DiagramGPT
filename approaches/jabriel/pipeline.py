"""The five pipelines compared in this research, for one prompt.

    P1  direct draw.io XML, zero-shot                         (model-layout)
    P2  direct draw.io XML, 1 dev example                      (model-layout)
    P3  P2 + validator-driven repair                           (model-layout)
    P4  JSON graph (constrained decoding) + renderer, 1 example (tool-layout)
    P5  P4 + validator-driven repair                           (tool-layout)

run_one(prompt_text, lang, pipeline, model, ...) -> dict(xml, llm_calls, finish_reason, seconds, history)

Repair (P3/P5): the answer is checked with the benchmark's own tools (validate_drawio,
drawio_to_graph, check_notation) plus a prompt-only coverage check (quoted names in the prompt
that no element carries). Problems are sent back; at most MAX_CALLS LLM calls in total; the answer
with the fewest problems is kept. The answer key is never used.
"""
import json
import re
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "tools")]
import inter  # noqa: E402
import llm  # noqa: E402
from check_notation import check  # noqa: E402
from detect import detect  # noqa: E402
from drawio_to_graph import to_graph  # noqa: E402
from prompt import build_messages, system_prompt  # noqa: E402
from render import render  # noqa: E402
from validate_drawio import validate  # noqa: E402

MAX_CALLS = 5     # benchmark rule
PIPELINES = {     # mode, shots, repair, layout
    "P1": ("xml", 0, False, "model-layout"),
    "P2": ("xml", 1, False, "model-layout"),
    "P3": ("xml", 1, True, "model-layout"),
    "P4": ("json", 1, False, "tool-layout"),
    "P5": ("json", 1, True, "tool-layout"),
}
EMPTY_XML = ('<mxfile>\n<diagram id="d1">\n<mxGraphModel>\n<root>\n<mxCell id="0"/>\n'
             '<mxCell id="1" parent="0"/>\n</root>\n</mxGraphModel>\n</diagram>\n</mxfile>\n')


# ----------------------------------------------------------------------------- checks (no answer key)
_QUOTED = re.compile(r'"([^"\n]{1,80})"|“([^”\n]{1,80})”')


def _n(s):
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s?]", " ", (s or "").lower())).strip()


def missing_names(prompt_text, labels):
    """Names quoted in the prompt that appear in no node/edge label (soft problem)."""
    have = [_n(x) for x in labels if x]
    out = []
    for m in _QUOTED.finditer(prompt_text):
        q = _n(m.group(1) or m.group(2))
        if q and not any(q == h or q in h for h in have) and q not in [_n(x) for x in out]:
            out.append(m.group(1) or m.group(2))
    return out


def problems_xml(xml, dt, prompt_text):
    """(hard, soft) problem lists for a draw.io answer."""
    with tempfile.NamedTemporaryFile("w", suffix=".drawio", delete=False, encoding="utf-8") as fh:
        fh.write(xml)
        path = fh.name
    try:
        v = validate(path, dt)
        hard = []
        if not v["parses"]:
            hard.append("The XML is not well-formed: " + (v["parse_error"] or ""))
        hard += [f"Schema: {e}" for e in v["xsd_errors"] if v["parses"]][:5]
        hard += [f"Edge end does not point to an existing vertex id: {d}" for d in v["dangling"]][:8]
        bad = [p for p in v["dgtype_problems"] if "not allowed" in p]
        hard += [p for p in v["dgtype_problems"] if "not allowed" not in p][:8]
        if bad:
            hard.append("Wrong dgType values (" + "; ".join(p.split(" not allowed")[0] for p in bad[:12]) +
                        f"). Use exactly these names. Node types: {', '.join(inter.VOCAB[dt]['nodes'])}. "
                        f"Edge types: {', '.join(inter.VOCAB[dt]['edges'])}.")
        hard += [f"Answer is incomplete or has placeholder text: {r}" for r in v["cutoff_reasons"]]
        soft = []
        if v["parses"]:
            g = to_graph(path, dt)
            if not g["nodes"]:
                hard.append("No vertex has a dgType, so the diagram is empty.")
            else:
                errs, _ = check(g)
                hard += [f"Notation: {e}" for e in errs][:10]
                labels = [n["label"] for n in g["nodes"]] + [e["label"] for e in g["edges"]]
                soft = [f'The text names "{q}" but no element has this label.'
                        for q in missing_names(prompt_text, labels)]
        return hard, soft
    finally:
        Path(path).unlink(missing_ok=True)


def problems_json(raw, dt, prompt_text):
    """(graph or None, hard, soft) for a JSON answer."""
    try:
        g = llm.extract_json(raw)
    except (ValueError, json.JSONDecodeError) as ex:
        return None, [f"The answer is not valid JSON: {ex}"], []
    hard = inter.validate(g, dt)
    soft = []
    if not hard:
        errs, _ = check(inter.to_key(g, dt))
        hard += [f"Notation: {e}" for e in errs][:10]
        labels = [n.get("label") for n in g["nodes"]] + [e.get("label") for e in g["edges"]]
        soft = [f'The text names "{q}" but no element has this label.'
                for q in missing_names(prompt_text, labels)]
    return g, hard, soft


def sanitize(g, dt):
    """Make a possibly broken graph renderable: drop bad nodes/edges, fix dangling parents."""
    if not isinstance(g, dict):
        return {"nodes": [], "edges": []}
    v = inter.VOCAB[dt]
    nodes, seen = [], set()
    for n in g.get("nodes") or []:
        if isinstance(n, dict) and isinstance(n.get("id"), str) and n["id"] not in seen \
                and n.get("type") in v["nodes"]:
            seen.add(n["id"])
            nodes.append({"id": n["id"], "type": n["type"], "label": str(n.get("label") or ""),
                          "parent": n.get("parent")})
    for n in nodes:
        if n["parent"] not in seen or n["parent"] == n["id"]:
            n["parent"] = None
    ids = {n["id"]: n for n in nodes}
    for n in nodes:   # break parent cycles
        cur, path = n["parent"], {n["id"]}
        while cur is not None:
            if cur in path:
                n["parent"] = None
                break
            path.add(cur)
            cur = ids[cur]["parent"]
    edges = [{"type": e["type"], "source": e["source"], "target": e["target"], "label": str(e.get("label") or "")}
             for e in g.get("edges") or [] if isinstance(e, dict) and e.get("type") in v["edges"]
             and e.get("source") in seen and e.get("target") in seen]
    return {"nodes": nodes, "edges": edges}


# ----------------------------------------------------------------------------- run one prompt
FEEDBACK = """Your answer has these problems:
{items}

Return the complete corrected {what}: all elements again, not only the changed parts, and nothing else."""


def run_one(prompt_text, lang, pipeline, model="qwen3:8b", task_id=None, temperature=0.0, seed=0,
            num_ctx=None, max_calls=MAX_CALLS):
    mode, shots, repair, _ = PIPELINES[pipeline]
    dt = detect(prompt_text)
    msgs = build_messages(prompt_text, dt, lang, task_id, shots, mode)
    if mode == "json":
        kw = dict(schema=inter.json_schema(dt), num_ctx=num_ctx or 8192, num_predict=3000)
    else:
        kw = dict(num_ctx=num_ctx or 12288, num_predict=7000)
    t0 = time.time()
    history, best = [], None
    calls = max_calls if repair else 1
    for i in range(calls):
        r = llm.chat(msgs, model, temperature=temperature, seed=seed, **kw)
        if mode == "json":
            g, hard, soft = problems_json(r["content"], dt, prompt_text)
            answer = g
        else:
            answer = llm.extract_xml(r["content"])
            hard, soft = problems_xml(answer, dt, prompt_text)
        if r["done_reason"] == "length":
            hard.insert(0, "The answer was cut off because it was too long; write it more compactly.")
        history.append({"call": i + 1, "done_reason": r["done_reason"], "prompt_tokens": r["prompt_tokens"],
                        "eval_tokens": r["eval_tokens"], "seconds": r["seconds"], "hard": hard, "soft": soft,
                        "raw": r["content"]})
        rank = (len(hard), len(soft))
        if best is None or rank < best[0]:
            best = (rank, answer, r["done_reason"])
        if not hard and not soft:
            break
        if i + 1 < calls:   # repair turn: drop the few-shot example to keep the context small
            what = "JSON object" if mode == "json" else "draw.io XML"
            prev = r["content"] if mode == "json" else answer
            msgs = [{"role": "system", "content": system_prompt(dt, mode)},
                    {"role": "user", "content": prompt_text.strip()},
                    {"role": "assistant", "content": prev},
                    {"role": "user", "content": FEEDBACK.format(
                        items="\n".join(f"- {p}" for p in (hard + soft)[:15]), what=what)}]
    (_, answer, finish) = best
    if mode == "json":
        xml = render(sanitize(answer, dt), dt) if answer is not None else EMPTY_XML
    else:
        xml = answer if answer and answer.strip() else EMPTY_XML
    return {"xml": xml, "diagram_type": dt, "llm_calls": len(history), "finish_reason": finish,
            "seconds": round(time.time() - t0, 1), "history": history}
