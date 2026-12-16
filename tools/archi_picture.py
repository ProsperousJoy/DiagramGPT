"""Pictures of ArchiMate views drawn by Archi (https://www.archimatetool.com), for the leaderboard pages.

Archi's command line imports an Open Group exchange file and writes its HTML report, which holds one PNG per view,
named by the view's identifier. Archi validates the file against the exchange format's XSD first: a file that does
not validate gets no picture here (the page then draws it with its own renderer).

Archi needs a display, so it runs under xvfb-run. Set ARCHI to the Archi executable (default: `Archi` on PATH).
Results are cached by the file's content hash in ~/.cache/diagramgpt/archi-v2/ (or ARCHI_CACHE).
"""
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

CACHE = Path(os.environ.get("ARCHI_CACHE", Path.home() / ".cache" / "diagramgpt" / "archi-v2"))


def executable():
    return os.environ.get("ARCHI") or shutil.which("Archi")


def available():
    return bool(executable()) and shutil.which("xvfb-run") is not None


def views(model_file, timeout=900):
    """{view identifier: path of its PNG} for an exchange file, or {} when Archi cannot open it.
    The outcome (and Archi's first error line) is cached in <cache>/<sha1>/result.json."""
    data = Path(model_file).read_bytes()
    key = hashlib.sha1(data).hexdigest()
    d = CACHE / key
    rf = d / "result.json"
    if rf.exists():
        r = json.loads(rf.read_text())
        return {v: str(d / f"{v}.png") for v in r["views"] if (d / f"{v}.png").exists()}
    if not available():
        return {}
    d.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "model.xml"
        src.write_bytes(data)
        rep = Path(tmp) / "report"
        p = subprocess.run(["xvfb-run", "-a", executable(), "-application", "com.archimatetool.commandline.app",
                            "-consoleLog", "-nosplash", "--xmlexchange.import", str(src), "--html.createReport",
                            str(rep)], capture_output=True, text=True, timeout=timeout)
        found = []
        for png in rep.glob("*/images/*.png"):
            shutil.copy(png, d / png.name)
            found.append(png.stem)
        error = ""
        if not found:
            text = (p.stdout + p.stderr).splitlines()
            # the reason Archi refused the file (an XSD or parse error), not desktop warnings (dbus, GTK) under xvfb
            lines = [x for x in text if "Exception" in x and "WARNING" not in x] or \
                    [x for x in text if "rror" in x and "WARNING" not in x and "dbind" not in x]
            error = lines[0].strip()[:300] if lines else f"Archi exited with code {p.returncode}"
    rf.write_text(json.dumps({"views": sorted(found), "error": error}))
    return {v: str(d / f"{v}.png") for v in found}


def error(model_file):
    """Archi's first error line for a file it could not open ("" if it opened or was never tried)."""
    rf = CACHE / hashlib.sha1(Path(model_file).read_bytes()).hexdigest() / "result.json"
    return json.loads(rf.read_text()).get("error", "") if rf.exists() else ""
