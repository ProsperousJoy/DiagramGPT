"""Run one pipeline over a split and write the benchmark run folder (spec section 3).

python approaches/jabriel/run.py --pipeline P4 --model qwen3:8b                  (all dev, en+id)
python approaches/jabriel/run.py --pipeline P1 --tasks dev-warung-uml_state --langs en
python approaches/jabriel/run.py --pipeline P3 --split tasks --run-id jabriel-qwen3_8b-P3-t0    (final runs only)

Writes runs/<run_id>/out/<task_id>.<lang>.drawio, run.json, log.jsonl, and raw/<task_id>.<lang>.json
(every LLM call with its problems, for error analysis). Re-running the same run_id resumes:
prompts already in log.jsonl are skipped. Score with: python approaches/jabriel/score.py runs/<run_id>
"""
import argparse
import json
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from pipeline import PIPELINES, run_one  # noqa: E402

APPROACH = {
    "P1": "direct draw.io XML, zero-shot",
    "P2": "direct draw.io XML, 1 leave-one-out dev example",
    "P3": "direct draw.io XML, 1 dev example, validator-driven repair (<=5 calls)",
    "P4": "JSON graph with constrained decoding, 1 dev example, deterministic renderer + auto-layout",
    "P5": "JSON graph with constrained decoding, 1 dev example, validator-driven repair, renderer + auto-layout",
}


def model_mem_gb(model):
    """Memory the loaded model takes according to Ollama (weights + KV cache)."""
    try:
        for m in requests.get("http://localhost:11434/api/ps", timeout=5).json().get("models", []):
            if m.get("name") == model or m.get("model") == model:
                return round(m.get("size", 0) / 1e9, 2)
    except requests.RequestException:
        pass
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pipeline", choices=PIPELINES, required=True)
    ap.add_argument("--model", default="qwen3:8b")
    ap.add_argument("--split", choices=["dev", "tasks"], default="dev")
    ap.add_argument("--tasks", nargs="*", help="task ids (default: whole split)")
    ap.add_argument("--langs", nargs="+", default=["en", "id"])
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--run-id")
    a = ap.parse_args()

    base = ROOT / "data" / a.split
    task_dirs = [base / t for t in a.tasks] if a.tasks else sorted(p for p in base.iterdir() if p.is_dir())
    run_id = a.run_id or f"jabriel-{a.model.replace(':', '_')}-{a.pipeline}-{a.split}-t{a.temperature:g}-s{a.seed}"
    run = ROOT / "runs" / run_id
    (run / "out").mkdir(parents=True, exist_ok=True)
    (run / "raw").mkdir(exist_ok=True)
    mode, shots, repair, layout = PIPELINES[a.pipeline]
    meta = {"run_id": run_id, "person": "jabriel", "profile": "cpu", "model": a.model,
            "runtime": "ollama", "approach": f"{a.pipeline}: {APPROACH[a.pipeline]}", "layout": layout,
            "temperature": a.temperature, "seed": a.seed,
            "max_new_tokens": 3000 if mode == "json" else 7000,
            "context": 8192 if mode == "json" else 12288, "langs": a.langs, "peak_mem_gb": None}
    try:
        meta["runtime"] = "ollama " + requests.get("http://localhost:11434/api/version", timeout=5).json()["version"]
    except requests.RequestException:
        pass
    old = json.loads((run / "run.json").read_text(encoding="utf-8")) if (run / "run.json").exists() else {}
    peak = old.get("peak_mem_gb") or 0
    log = run / "log.jsonl"
    done = set()
    if log.exists():
        for line in log.read_text(encoding="utf-8").splitlines():
            if line.strip():
                j = json.loads(line)
                done.add((j["task_id"], j["lang"]))

    todo = [(d, lang) for d in task_dirs for lang in a.langs if (d.name, lang) not in done]
    print(f"{run_id}: {len(todo)} prompts to run ({len(done)} already done)")
    for k, (d, lang) in enumerate(todo, 1):
        text = (d / f"prompt.{lang}.md").read_text(encoding="utf-8")
        t0 = time.time()
        try:
            res = run_one(text, lang, a.pipeline, a.model, task_id=d.name,
                          temperature=a.temperature, seed=a.seed)
        except Exception as ex:  # noqa: BLE001  (keep the run going; record the failure)
            res = {"xml": None, "llm_calls": 0, "finish_reason": f"error: {ex}", "history": [],
                   "seconds": round(time.time() - t0, 1)}
        if res["xml"]:
            (run / "out" / f"{d.name}.{lang}.drawio").write_text(res["xml"], encoding="utf-8")
        (run / "raw" / f"{d.name}.{lang}.json").write_text(
            json.dumps({k2: v for k2, v in res.items() if k2 != "xml"}, ensure_ascii=False, indent=1),
            encoding="utf-8")
        hist = res["history"]
        entry = {"task_id": d.name, "lang": lang, "seconds": res["seconds"], "llm_calls": res["llm_calls"],
                 "finish_reason": res["finish_reason"],
                 "prompt_tokens": sum(h["prompt_tokens"] for h in hist),
                 "eval_tokens": sum(h["eval_tokens"] for h in hist),
                 "problems_left": min((len(h["hard"]) + len(h["soft"]) for h in hist), default=None)}
        with log.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(entry, ensure_ascii=False) + "\n")
        mem = model_mem_gb(a.model)
        if mem:
            peak = max(peak, mem)
        meta["peak_mem_gb"] = peak or None
        (run / "run.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
        print(f"[{k}/{len(todo)}] {d.name}.{lang}: {entry['seconds']}s, calls={entry['llm_calls']}, "
              f"{entry['finish_reason']}, problems_left={entry['problems_left']}", flush=True)
    (run / "run.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
    print(f"done -> {run}")


if __name__ == "__main__":
    main()
