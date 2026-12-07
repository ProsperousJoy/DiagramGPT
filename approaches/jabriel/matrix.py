"""Run several pipelines x models one after another (e.g. overnight), then summarise.

python approaches/jabriel/matrix.py                                   # P4 P5 P1 P2 P3 on qwen3:8b, all dev, en+id
python approaches/jabriel/matrix.py --pipelines P4 P1 --models qwen3:8b qwen3.5:9b
python approaches/jabriel/matrix.py --tasks dev-library-bpmn_basic --langs en   # quick smoke test

Each run is resumable (run.py skips prompts already logged), so if the laptop sleeps or the
script is stopped, start the same command again. Progress goes to runs/matrix.log as well.
Fast JSON pipelines run first so partial results are useful early.
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path

import requests

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def say(msg, log):
    line = f"{time.strftime('%Y-%m-%d %H:%M:%S')}  {msg}"
    print(line, flush=True)
    with log.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pipelines", nargs="+", default=["P4", "P5", "P1", "P2", "P3"])
    ap.add_argument("--models", nargs="+", default=["qwen3:8b"])
    ap.add_argument("--split", choices=["dev", "tasks"], default="dev")
    ap.add_argument("--tasks", nargs="*")
    ap.add_argument("--langs", nargs="+", default=["en", "id"])
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()

    (ROOT / "runs").mkdir(exist_ok=True)
    log = ROOT / "runs" / "matrix.log"
    try:
        have = {m["name"] for m in requests.get("http://localhost:11434/api/tags", timeout=10).json()["models"]}
    except requests.RequestException:
        sys.exit("Ollama is not running: start the Ollama app first.")
    missing = [m for m in a.models if m not in have]
    if missing:
        sys.exit(f"models not pulled yet: {missing}  (ollama pull <model>)")
    loaded = [m["name"] for m in requests.get("http://localhost:11434/api/ps", timeout=10).json().get("models", [])]
    if loaded:
        say(f"note: models already in memory: {loaded} (they share the 16 GB RAM)", log)

    run_ids = []
    for model in a.models:
        for p in a.pipelines:
            suffix = "-smoke" if a.tasks else ""
            run_id = f"jabriel-{model.replace(':', '_')}-{p}-{a.split}-t{a.temperature:g}-s{a.seed}{suffix}"
            run_ids.append(run_id)
            say(f"start {run_id}", log)
            t0 = time.time()
            cmd = [sys.executable, str(HERE / "run.py"), "--pipeline", p, "--model", model, "--split", a.split,
                   "--langs", *a.langs, "--temperature", str(a.temperature), "--seed", str(a.seed),
                   "--run-id", run_id]
            if a.tasks:
                cmd += ["--tasks", *a.tasks]
            rc = subprocess.call(cmd, cwd=ROOT)
            say(f"end   {run_id}  exit={rc}  {(time.time() - t0) / 60:.1f} min", log)
    subprocess.call([sys.executable, str(HERE / "summarize.py"), *[str(ROOT / "runs" / r) for r in run_ids]],
                    cwd=ROOT)


if __name__ == "__main__":
    main()
