#!/usr/bin/env python3
"""One command from your model to the leaderboard.

    python3 submit.py approaches/<you>/approach.py --person <you> --profile gpu
    python3 submit.py --baseline plain --model <model> --endpoint http://localhost:8080/v1 --person <you> --profile gpu

What it does, in order:
 1. puts you on your own branch (named after --person if you are on main) and merges the latest main into it,
    so you have the current tasks, scorer and leaderboard workflow;
 2. takes the latest benchmark round (data/tasks/rounds/), or --round;
 3. sends every prompt of the round (English and Indonesian) to your approach, or to one of the control baselines
    on your own OpenAI-compatible server, and writes runs/<run_id>/ (out/, run.json, log.jsonl); re-running resumes;
 4. scores the run locally and prints the result;
 5. commits runs/<run_id>/ and pushes your branch; the leaderboard workflow then scores it on GitHub and the page
    updates in a few minutes. --no-push stops after step 4.

Your approach is a Python file with one function (see approaches/example/approach.py):

    def generate(prompt: str, task: dict, lang: str) -> str | tuple[str, int]:
        # return the diagram file (BPMN XML, ArchiMate exchange XML or UML XMI), or (file, number of LLM calls)

and optionally MODEL, APPROACH, RUNTIME, TEMPERATURE, SEED constants that are written to run.json.
Rules (README): local model only, at most 5 LLM calls per prompt, tune on the dev split only.
"""
import argparse
import importlib.util
import json
import re
import subprocess
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "baselines"))


def sh(*args, check=True):
    p = subprocess.run(args, cwd=ROOT, capture_output=True, text=True)
    if check and p.returncode:
        raise SystemExit(f"\n`{' '.join(args)}` failed:\n{p.stdout}{p.stderr}")
    return p.stdout.strip()


def slug(s):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", str(s)).strip("-")[:60] or "x"


def step(n, text):
    print(f"\n[{n}/5] {text}", flush=True)


def update_branch(person, push):
    branch = sh("git", "rev-parse", "--abbrev-ref", "HEAD")
    if not push:
        print(f"  --no-push: staying on '{branch}', not merging main")
        return branch
    if branch in ("main", "master"):
        branch = slug(person)
        exists = sh("git", "branch", "--list", branch)
        sh("git", "checkout", branch) if exists else sh("git", "checkout", "-b", branch)
        print(f"  you were on main: switched to your branch '{branch}'")
    if push:
        sh("git", "fetch", "-q", "origin", "main")
        merged = subprocess.run(["git", "merge", "--no-edit", "-q", "origin/main"], cwd=ROOT, capture_output=True,
                                text=True)
        if merged.returncode:
            subprocess.run(["git", "merge", "--abort"], cwd=ROOT, capture_output=True)
            raise SystemExit("  merging main into your branch has conflicts; resolve them (git merge origin/main), "
                             "then run submit.py again.")
        print(f"  branch '{branch}' is up to date with main")
    return branch


def latest_round(name):
    rounds = sorted((ROOT / "data" / "tasks" / "rounds").glob("round-*.json"))
    if not rounds:
        raise SystemExit("no benchmark round in data/tasks/rounds/")
    f = ROOT / "data" / "tasks" / "rounds" / f"{name}.json" if name else rounds[-1]
    if not f.exists():
        raise SystemExit(f"round {name} not found; available: {', '.join(r.stem for r in rounds)}")
    return json.loads(f.read_text())


def run_approach(path, a, rnd):
    import common as C
    from xmlscore.score import load_tasks
    spec = importlib.util.spec_from_file_location("approach", path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(Path(path).resolve().parent))
    spec.loader.exec_module(mod)
    if not hasattr(mod, "generate"):
        raise SystemExit(f"{path} has no generate(prompt, task, lang) function")
    model = a.model or getattr(mod, "MODEL", None)
    if not model:
        raise SystemExit("name your model: MODEL = '...' in the approach file, or --model")
    approach = getattr(mod, "APPROACH", Path(path).parent.name)
    rid = a.run_id or f"{slug(a.person)}-{slug(model)}-{slug(approach)}-{rnd['round']}"
    run_json = {"run_id": rid, "person": a.person, "profile": a.profile, "model": model,
                "runtime": getattr(mod, "RUNTIME", ""), "approach": approach,
                "temperature": getattr(mod, "TEMPERATURE", 0.0), "seed": getattr(mod, "SEED", 0),
                "langs": a.langs.split(","), "round": rnd["round"], "code": str(Path(path).resolve().relative_to(ROOT))
                if Path(path).resolve().is_relative_to(ROOT) else str(path)}
    w = C.RunWriter(ROOT / "runs" / rid, run_json)
    tasks = load_tasks()
    todo = [(tasks[i], lang) for i in rnd["tasks"] for lang in run_json["langs"] if lang in tasks[i]["prompts"]]
    for k, (t, lang) in enumerate(todo, 1):
        if w.done(t, lang):
            continue
        prompt = (ROOT / t["prompts"][lang]).read_text(encoding="utf-8")
        t0 = time.time()
        try:
            res = mod.generate(prompt, t, lang)
        except Exception:  # noqa: BLE001  one failing prompt must not stop the run; re-running retries it
            print(f"  [{k}/{len(todo)}] {t['id']}.{lang}  ERROR (not saved; run again to retry)\n"
                  + traceback.format_exc(limit=3))
            continue
        text, calls = res if isinstance(res, tuple) else (res, 1)
        xml = text if text.lstrip().startswith("<") else C.extract_xml(text, t["language"])
        w.write(t, lang, xml, text, time.time() - t0, calls, "stop")
        flag = "  (more than 5 LLM calls: this prompt scores 0)" if calls > 5 else ""
        print(f"  [{k}/{len(todo)}] {t['id']}.{lang}  {time.time() - t0:.0f}s  calls={calls}{flag}", flush=True)
    return rid


def run_baseline(a, rnd):
    import run_baseline as RB
    argv = ["--method", a.baseline, "--model", a.model, "--endpoint", a.endpoint, "--person", a.person,
            "--profile", a.profile, "--round", rnd["round"], "--langs", a.langs]
    if a.run_id:
        argv += ["--run-id", a.run_id]
    RB.main(argv)
    return a.run_id or f"{a.person}-{a.model.replace('/', '_').replace(':', '_')}-{a.baseline}-greedy-{rnd['round']}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("approach", nargs="?", help="your approach file with generate(prompt, task, lang)")
    ap.add_argument("--baseline", choices=["plain", "constrained", "json"], help="run a control baseline instead")
    ap.add_argument("--model", help="model name (baseline: as your server knows it)")
    ap.add_argument("--endpoint", default="http://localhost:8080/v1", help="OpenAI-compatible server (baseline)")
    ap.add_argument("--person", required=True, help="your name: names your branch and your run")
    ap.add_argument("--profile", required=True, choices=["cpu", "gpu"], help="cpu: 16 GB RAM; gpu: RAM + VRAM <= 16 GB")
    ap.add_argument("--round", help="benchmark round (default: the latest)")
    ap.add_argument("--langs", default="en,id")
    ap.add_argument("--run-id")
    ap.add_argument("--no-push", action="store_true", help="run and score locally only")
    a = ap.parse_args()
    if bool(a.approach) == bool(a.baseline):
        raise SystemExit("give either an approach file or --baseline")
    if a.baseline and not a.model:
        raise SystemExit("--baseline needs --model")

    step(1, "branch")
    branch = update_branch(a.person, not a.no_push)
    step(2, "benchmark round")
    rnd = latest_round(a.round)
    print(f"  {rnd['round']}: {len(rnd['tasks'])} tasks x {a.langs} (seed {rnd['seed']})")
    step(3, "running your model on every prompt of the round")
    rid = run_baseline(a, rnd) if a.baseline else run_approach(a.approach, a, rnd)
    step(4, "scoring locally")
    import run_all
    run_all.main([str(ROOT / "runs" / rid), "--split", "test"])
    if a.no_push:
        print(f"\n--no-push: nothing pushed. Your run is in runs/{rid}/")
        return
    step(5, "pushing to the leaderboard")
    sh("git", "add", f"runs/{rid}")
    if sh("git", "diff", "--cached", "--name-only"):
        sh("git", "commit", "-q", "-m", f"Run {rid} ({rnd['round']})")
    sh("git", "push", "-q", "-u", "origin", branch)
    remote = sh("git", "remote", "get-url", "origin")
    m = re.search(r"github\.com[:/](.+?)/(.+?)(?:\.git)?$", remote)
    if m:
        owner, repo = m.groups()
        print(f"  pushed branch '{branch}'. The leaderboard workflow scores it now:\n"
              f"    https://github.com/{owner}/{repo}/actions/workflows/leaderboard.yml\n"
              f"  and the page updates in a few minutes:\n"
              f"    https://{owner.lower()}.github.io/{repo}/")
    else:
        print(f"  pushed branch '{branch}'.")


if __name__ == "__main__":
    main()
