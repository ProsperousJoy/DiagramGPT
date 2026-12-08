#!/usr/bin/env python3
"""Collect runs/<run_id>/ folders from every branch, score new or changed ones, rebuild the leaderboard.

Run by .github/workflows/leaderboard.yml on every push that touches runs/. Scoring always uses the
answer keys and harness of the checked-out commit (main), never a branch's own copy.

  leaderboard/runs/<run_id>/summary.<split>.json, report.<split>.md, scores.<split>.csv, details.<split>.json, meta.json
  LEADERBOARD.md                 markdown tables (dev + test), one per hardware profile
  site/index.html                the same as a web page with per-prompt drill-down (published with GitHub Pages)
  site/runs/<run_id>/out/        the run's .drawio outputs, so the page can render them (not committed)

Usage: python3 tools/ci_leaderboard.py [--refs 'refs/remotes/origin/*'] [--no-render] [--force]
"""
import argparse, hashlib, json, shutil, subprocess, sys, tarfile, io, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
LB = ROOT / "leaderboard" / "runs"
WORK = ROOT / ".lb_work"
HARNESS_FILES = ["tools/run_all.py", "tools/score_graph.py", "tools/layout_score.py", "tools/render.py",
                 "tools/validate_drawio.py", "tools/drawio_to_graph.py", "schema/drawio.xsd", "schema/vocab.yaml"]


def git(*args, binary=False):
    out = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True)
    return out.stdout if binary else out.stdout.decode()


def harness_hash():
    h = hashlib.sha256()
    for f in HARNESS_FILES:
        h.update((ROOT / f).read_bytes())
    for f in sorted((ROOT / "data").glob("*/*/key.json")):
        h.update(f.read_bytes())
    return h.hexdigest()[:16]


def branches(pattern):
    refs = git("for-each-ref", "--format=%(refname)", pattern).split()
    return [r for r in refs if not r.endswith("/HEAD")]


def runs_in(ref):
    try:
        names = git("ls-tree", "-d", "--name-only", f"{ref}:runs").split()
    except subprocess.CalledProcessError:
        return []
    return names


def extract(ref, run_id, dest):
    data = git("archive", "--format=tar", ref, f"runs/{run_id}", binary=True)
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as tf:
        for m in tf.getmembers():
            if not m.isfile():
                continue
            parts = Path(m.name).parts  # runs/<id>/...
            rel = Path(*parts[2:])
            if rel.parts and rel.parts[0] in ("raw", "png"):
                continue
            target = dest / rel
            if not str(target.resolve()).startswith(str(dest.resolve())):
                continue  # no path tricks
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(tf.extractfile(m).read())


def content_hash(d):
    h = hashlib.sha256()
    for f in sorted(d.rglob("*")):
        if f.is_file() and f.name in ("run.json", "log.jsonl") or (f.is_file() and f.parent.name == "out"):
            h.update(str(f.relative_to(d)).encode())
            h.update(f.read_bytes())
    return h.hexdigest()[:16]


def splits_present(d):
    outs = {p.name.rsplit(".", 2)[0] for p in (d / "out").glob("*.drawio")} if (d / "out").exists() else set()
    test = {p.name for p in (ROOT / "data/tasks").iterdir() if p.is_dir()}
    dev = {p.name for p in (ROOT / "data/dev").iterdir() if p.is_dir()}
    return [s for s, ids in (("dev", dev), ("test", test)) if outs & ids]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--refs", default="refs/remotes/origin/*")
    ap.add_argument("--no-render", action="store_true")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args(argv)
    import run_all
    hh = harness_hash()
    LB.mkdir(parents=True, exist_ok=True)
    seen = {}
    shutil.rmtree(ROOT / "site", ignore_errors=True)
    for ref in branches(a.refs):
        branch = ref.split("/", 3)[-1]
        for rid in runs_in(ref):
            key = rid if rid not in seen else f"{rid}@{branch.replace('/', '_')}"
            seen[key] = branch
            src = WORK / key
            extract(ref, rid, src)
            if (src / "out").is_dir():
                shutil.copytree(src / "out", ROOT / "site" / "runs" / key / "out", dirs_exist_ok=True)
            if not (src / "run.json").exists():
                print(f"skip {branch}:{rid} (no run.json)")
                continue
            dst = LB / key
            meta_f = dst / "meta.json"
            ch = content_hash(src)
            meta = json.loads(meta_f.read_text()) if meta_f.exists() else {}
            if not a.force and meta.get("content") == ch and meta.get("harness") == hh:
                print(f"up to date {branch}:{rid}")
                continue
            splits = splits_present(src)
            print(f"scoring {branch}:{rid} splits={splits}", flush=True)
            for split in splits:
                args = [str(src), "--split", split] + (["--no-render"] if a.no_render else [])
                run_all.main(args)
            dst.mkdir(parents=True, exist_ok=True)
            for f in src.glob("*.*"):
                if f.name.startswith(("summary.", "report.", "scores.", "details.")):
                    shutil.copy(f, dst / f.name)
            for split in splits:  # tag the branch in the summary for display
                sf = dst / f"summary.{split}.json"
                s = json.loads(sf.read_text())
                s["branch"] = branch
                s["scored_at"] = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
                sf.write_text(json.dumps(s, indent=2, ensure_ascii=False))
            meta_f.write_text(json.dumps({"content": ch, "harness": hh, "branch": branch, "run_id": rid,
                                          "splits": splits}, indent=2))
    # drop runs that no longer exist on any branch
    for d in LB.iterdir():
        if d.is_dir() and d.name not in seen:
            print(f"removing {d.name} (no longer on any branch)")
            shutil.rmtree(d)
    shutil.rmtree(WORK, ignore_errors=True)
    import leaderboard, leaderboard_site
    md = []
    for split in ("dev", "test"):
        if list(LB.glob(f"*/summary.{split}.json")):
            md.append(leaderboard.build(split, LB))
    (ROOT / "LEADERBOARD.md").write_text(
        "<!-- generated by tools/ci_leaderboard.py; do not edit -->\n" +
        ("\n\n".join(md) if md else "# Leaderboard\n\nNo runs yet. Push a `runs/<run_id>/` folder to your branch.") + "\n")
    leaderboard_site.write(LB, ROOT / "site" / "index.html")
    print("wrote LEADERBOARD.md and site/index.html")


if __name__ == "__main__":
    sys.exit(main())
