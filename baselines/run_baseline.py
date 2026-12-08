#!/usr/bin/env python3
"""Run one of the 3 control baselines against a local OpenAI-compatible server. One LLM call per prompt.

  plain        task prompt + output-format instructions, no examples, no checks; model writes the XML
  constrained  same prompt, but a GBNF grammar forces well-formed draw.io XML (llama.cpp server only)
  json         model lists nodes and edges as JSON (schema-constrained when the server supports it);
               code builds the XML with an automatic layered layout (tools/key_to_drawio.py)

Example (llama.cpp:  llama-server -m model.gguf -c 16384 --port 8080):
  python3 baselines/run_baseline.py --method plain --endpoint http://localhost:8080/v1 \\
      --model qwen2.5-coder-7b-q4_k_m --person A --profile gpu --split dev
Ollama: --endpoint http://localhost:11434/v1 --model qwen2.5-coder:7b   (plain and json only)

Writes runs/<run_id>/{run.json,log.jsonl,out/,raw/}; re-running resumes where it stopped.
Score with: python3 tools/run_all.py runs/<run_id> --split dev
"""
import argparse, json, sys, traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import common as C  # noqa: E402
from key_to_drawio import key_to_drawio  # noqa: E402

EMPTY = '<mxfile><diagram name="Page-1"><mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>' \
        '</root></mxGraphModel></diagram></mxfile>'


def json_to_key(d, dt):
    nodes, ids = [], set()
    for i, n in enumerate(d.get("nodes") or []):
        if not isinstance(n, dict):
            continue
        nid = str(n.get("id") or f"n{i + 1}")
        if nid in ids or nid in ("0", "1"):
            nid = f"n_{i + 1}"
        ids.add(nid)
        nodes.append({"id": nid, "type": str(n.get("type") or ""), "label": str(n.get("label") or ""),
                      "parent": n.get("parent")})
    no_containers = dt in ("uml_class", "uml_sequence")  # parent cannot mean containment here
    for n in nodes:  # drop parents that do not exist or point at themselves
        if no_containers or n["parent"] not in ids or n["parent"] == n["id"]:
            n["parent"] = None
    byid = {x["id"]: x for x in nodes}
    for n in nodes:  # break parent cycles
        chain, p = {n["id"]}, n["parent"]
        while p is not None:
            if p in chain:
                n["parent"] = None
                break
            chain.add(p)
            p = byid[p]["parent"]
    edges = []
    for i, e in enumerate(d.get("edges") or []):
        if not isinstance(e, dict):
            continue
        o = e.get("order")
        edges.append({"id": f"e_{i + 1}", "type": str(e.get("type") or ""), "source": str(e.get("source")),
                      "target": str(e.get("target")), "label": str(e.get("label") or ""),
                      "order": o if isinstance(o, int) else (i + 1 if dt == "uml_sequence" else None)})
    return {"diagram_type": dt, "nodes": nodes, "edges": edges}


def run_one(client, method, dt, prompt, a):
    if method == "plain":
        raw, fin, _ = client.chat(C.xml_system_prompt(dt), prompt, a.temperature, a.seed, a.max_tokens)
        return C.extract_mxfile(raw), raw, fin
    if method == "constrained":
        raw, fin, _ = client.chat(C.xml_system_prompt(dt), prompt, a.temperature, a.seed, a.max_tokens,
                                  grammar=C.drawio_grammar(dt))
        return C.extract_mxfile(raw), raw, fin
    if method == "json":
        # servers differ: llama-server/Ollama/LM Studio take json_schema, llama-cpp-python takes json_object+schema.
        # A rejected request generates nothing, so trying the next form is still one LLM call.
        forms = [{}] if a.no_schema else [
            {"response_format": {"type": "json_schema", "json_schema": {"name": "diagram", "strict": True,
                                                                         "schema": C.json_schema(dt)}}},
            {"response_format": {"type": "json_object", "schema": C.json_schema(dt)}},
            {"response_format": {"type": "json_object"}}, {}]
        for k, extra in enumerate(forms):
            try:
                raw, fin, _ = client.chat(C.json_system_prompt(dt), prompt, a.temperature, a.seed, a.max_tokens,
                                          **extra)
                break
            except C.Rejected:
                if k == len(forms) - 1:
                    raise
        try:
            key = json_to_key(C.extract_json(raw), dt)
            # edges whose endpoints are missing are kept out of the file (the model failed to name the node)
            ids = {n["id"] for n in key["nodes"]}
            key["edges"] = [e for e in key["edges"] if e["source"] in ids and e["target"] in ids]
            xml = key_to_drawio(key, "en") if key["nodes"] else EMPTY
        except Exception:  # noqa: BLE001  invalid JSON -> an empty diagram (scores 0 on F1)
            xml = EMPTY
        return xml, raw, fin
    raise ValueError(method)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--method", required=True, choices=["plain", "constrained", "json"])
    ap.add_argument("--endpoint", default="http://localhost:8080/v1")
    ap.add_argument("--model", required=True, help="model name as the server knows it (and logged in run.json)")
    ap.add_argument("--person", default="baseline")
    ap.add_argument("--profile", required=True, choices=["cpu", "gpu"])
    ap.add_argument("--runtime", default="", help="e.g. 'llama.cpp b4500' (logged)")
    ap.add_argument("--split", default="dev", choices=["test", "dev"])
    ap.add_argument("--tasks", default="*", help="glob on task id")
    ap.add_argument("--shard", default="0/1", help="i/n: run only every n-th task starting at i (parallel runners)")
    ap.add_argument("--langs", default="en,id")
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--max-tokens", type=int, default=8192)
    ap.add_argument("--context", type=int, default=16384, help="logged only; set it on the server")
    ap.add_argument("--peak-mem-gb", type=float, default=None, help="logged only; measure on your machine")
    ap.add_argument("--timeout", type=int, default=1800, help="seconds per LLM request (raise on slow CPUs)")
    ap.add_argument("--no-schema", action="store_true", help="json method without response_format")
    ap.add_argument("--run-id")
    ap.add_argument("--runs-dir", default=str(C.ROOT / "runs"))
    a = ap.parse_args(argv)
    langs = a.langs.split(",")
    rid = a.run_id or f"{a.person}-{a.model.replace('/', '_').replace(':', '_')}-{a.method}-" \
        f"{'greedy' if a.temperature == 0 else f's{a.seed}'}"
    approach = {"plain": "control: plain prompt", "constrained": "control: GBNF-constrained XML",
                "json": "control: JSON + auto-layout"}[a.method]
    run_json = {"run_id": rid, "person": a.person, "profile": a.profile, "model": a.model, "runtime": a.runtime,
                "approach": approach, "layout": "tool-layout" if a.method == "json" else "model-layout",
                "temperature": a.temperature, "seed": a.seed, "max_new_tokens": a.max_tokens,
                "context": a.context, "langs": langs, "peak_mem_gb": a.peak_mem_gb}
    w = C.RunWriter(Path(a.runs_dir) / rid, run_json)
    client = C.Client(a.endpoint, a.model, timeout=a.timeout)
    si, sn = (int(x) for x in a.shard.split("/"))
    tasks = [t for k, t in enumerate(C.task_dirs(a.split, a.tasks)) if k % sn == si]
    for k, td in enumerate(tasks):
        dt = json.loads((td / "task.json").read_text())["diagram_type"]
        for lang in langs:
            if w.done(td.name, lang):
                continue
            prompt = (td / f"prompt.{lang}.md").read_text()
            t0 = C.now()
            try:
                xml, raw, fin = run_one(client, a.method, dt, prompt, a)
            except Exception:  # noqa: BLE001  server/network error: write nothing, a re-run retries it
                traceback.print_exc()
                print(f"[{k + 1}/{len(tasks)}] {td.name}.{lang}  ERROR (not saved; re-run to retry)", flush=True)
                continue
            w.write(td.name, lang, xml, raw, C.now() - t0, 1, fin)
            print(f"[{k + 1}/{len(tasks)}] {td.name}.{lang}  {C.now() - t0:.0f}s  finish={fin}", flush=True)
    print(f"done: {w.dir}\nscore: python3 tools/run_all.py {w.dir} --split {a.split}")


if __name__ == "__main__":
    sys.exit(main())
