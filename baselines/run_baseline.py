#!/usr/bin/env python3
"""Run one of the 3 control baselines against a local OpenAI-compatible server. One LLM call per prompt.

  plain        task prompt + the format's rules and type names; the model writes the XML (BPMN 2.0 XML, ArchiMate
               exchange XML or UML XMI)
  constrained  same, but a GBNF grammar forces well-formed XML whose element names are the format's own
               (from the official XSDs / UML.xmi) - llama.cpp server only
  json         the model lists elements and relationships as JSON (schema-constrained when the server supports it);
               code builds the XML with an automatic layout (baselines/build.py)

Example (llama.cpp:  llama-server -m model.gguf -c 16384 --port 8080):
  python3 baselines/run_baseline.py --method plain --endpoint http://localhost:8080/v1 \\
      --model qwen2.5-coder-7b-q4_k_m --person A --profile gpu --split dev
Ollama: --endpoint http://localhost:11434/v1 --model qwen2.5-coder:7b   (plain and json only)

Tasks and prompts come from data/tasks/manifest.jsonl. --langs: en, id (template prompts, every task), en-text, de-text
(source descriptions, some tasks). Writes runs/<run_id>/{run.json,log.jsonl,out/,raw/}; re-running resumes.
Score with: python3 tools/run_all.py runs/<run_id> --split dev
"""
import argparse
import fnmatch
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import common as C  # noqa: E402
from xmlscore.score import load_tasks, round_task_ids  # noqa: E402


def run_one(client, method, task, prompt, a):
    lang = task["language"]
    if method == "plain":
        raw, fin, _ = client.chat(C.xml_system_prompt(lang), prompt, a.temperature, a.seed, a.max_tokens)
        return C.extract_xml(raw, lang), raw, fin
    if method == "constrained":
        raw, fin, _ = client.chat(C.xml_system_prompt(lang), prompt, a.temperature, a.seed, a.max_tokens,
                                  grammar=C.grammar(lang))
        return C.extract_xml(raw, lang), raw, fin
    if method == "json":
        # servers differ: llama-server/Ollama/LM Studio take json_schema, llama-cpp-python takes json_object+schema.
        # A rejected request generates nothing, so trying the next form is still one LLM call.
        forms = [{}] if a.no_schema else [
            {"response_format": {"type": "json_schema", "json_schema": {"name": "diagram", "strict": True,
                                                                         "schema": C.json_schema(lang)}}},
            {"response_format": {"type": "json_object", "schema": C.json_schema(lang)}},
            {"response_format": {"type": "json_object"}}, {}]
        for k, extra in enumerate(forms):
            try:
                raw, fin, _ = client.chat(C.json_system_prompt(lang), prompt, a.temperature, a.seed, a.max_tokens,
                                          **extra)
                break
            except C.Rejected:
                if k == len(forms) - 1:
                    raise
        try:
            xml = build.build(lang, C.extract_json(raw), task["title"])
        except Exception:  # noqa: BLE001  invalid JSON -> the reply itself (scores as not parsing)
            xml = raw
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
    ap.add_argument("--language", choices=["bpmn", "archimate", "uml"], help="only tasks of this language")
    ap.add_argument("--shard", default="0/1", help="i/n: run only every n-th task starting at i (parallel runners)")
    ap.add_argument("--langs", default="en,id")
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--max-tokens", type=int, default=8192)
    ap.add_argument("--context", type=int, default=16384, help="logged only; set it on the server")
    ap.add_argument("--peak-mem-gb", type=float, default=None, help="logged only; measure on your machine")
    ap.add_argument("--timeout", type=int, default=1800, help="seconds per LLM request (raise on slow CPUs)")
    ap.add_argument("--no-schema", action="store_true", help="json method without response_format")
    ap.add_argument("--max-minutes", type=float, default=None,
                    help="stop starting new prompts after this many minutes (resume later by re-running)")
    ap.add_argument("--round", help="run the tasks of data/tasks/rounds/<ROUND>.json (instead of --split/--tasks)")
    ap.add_argument("--run-id")
    ap.add_argument("--runs-dir", default=str(C.ROOT / "runs"))
    a = ap.parse_args(argv)
    langs = a.langs.split(",")
    rid = a.run_id or f"{a.person}-{a.model.replace('/', '_').replace(':', '_')}-{a.method}-" \
        f"{'greedy' if a.temperature == 0 else f's{a.seed}'}" + (f"-{a.round}" if a.round else "")
    approach = {"plain": "control: plain prompt", "constrained": "control: GBNF-constrained XML",
                "json": "control: JSON + auto-layout"}[a.method]
    run_json = {"run_id": rid, "person": a.person, "profile": a.profile, "model": a.model, "runtime": a.runtime,
                "approach": approach, "layout": "tool-layout" if a.method == "json" else "model-layout",
                "temperature": a.temperature, "seed": a.seed, "max_new_tokens": a.max_tokens,
                "context": a.context, "langs": langs, "peak_mem_gb": a.peak_mem_gb}
    if a.round:
        run_json["round"] = a.round
    w = C.RunWriter(Path(a.runs_dir) / rid, run_json)
    client = C.Client(a.endpoint, a.model, timeout=a.timeout)
    si, sn = (int(x) for x in a.shard.split("/"))
    if a.round:
        all_tasks = load_tasks()
        tasks = [all_tasks[i] for i in round_task_ids(a.round)]
    else:
        tasks = [t for t in load_tasks().values() if t["split"] == a.split and fnmatch.fnmatch(t["id"], a.tasks)]
    tasks = [t for t in tasks if a.language is None or t["language"] == a.language]
    tasks = [t for k, t in enumerate(tasks) if k % sn == si]
    start = C.now()
    for k, t in enumerate(tasks):
        for lang in langs:
            if lang not in t["prompts"] or w.done(t, lang):
                continue
            if a.max_minutes and (C.now() - start) / 60 > a.max_minutes:
                print(f"time budget of {a.max_minutes} min used; stopping (re-run to resume)", flush=True)
                print(f"done: {w.dir}")
                return
            prompt = (C.ROOT / t["prompts"][lang]).read_text()
            t0 = C.now()
            try:
                xml, raw, fin = run_one(client, a.method, t, prompt, a)
            except Exception:  # noqa: BLE001  server/network error: write nothing, a re-run retries it
                traceback.print_exc()
                print(f"[{k + 1}/{len(tasks)}] {t['id']}.{lang}  ERROR (not saved; re-run to retry)", flush=True)
                continue
            w.write(t, lang, xml, raw, C.now() - t0, 1, fin)
            print(f"[{k + 1}/{len(tasks)}] {t['id']}.{lang}  {C.now() - t0:.0f}s  finish={fin}", flush=True)
    print(f"done: {w.dir}\nscore: python3 tools/run_all.py {w.dir} --split {a.split}")


if __name__ == "__main__":
    sys.exit(main())
