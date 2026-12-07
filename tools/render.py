#!/usr/bin/env python3
"""Metric 5: render each draw.io file to PNG and check the image is not blank.

Backends (auto picks the first that works):
  cli     draw.io desktop CLI (`drawio` or `draw.io` on PATH; uses xvfb-run on Linux if present)
  viewer  draw.io's own renderer (viewer-static.min.js, Apache-2.0, downloaded once to
          ~/.cache/diagramgpt/) in headless Chromium via Playwright
The viewer backend also returns the rendered geometry ("states": vertex boxes and routed edge points),
which layout_score uses for exact edge paths. Non-blank = at least 0.1% of pixels differ from the background and the image is >= 20x20 px.

Usage: python3 tools/render.py FILE.drawio [...] [--out DIR] [--backend auto|cli|viewer]
Function: Renderer(backend="auto").render(path, png_path) -> dict
"""
import argparse, json, os, shutil, subprocess, sys, urllib.request
from pathlib import Path

import numpy as np
from PIL import Image

CACHE = Path(os.environ.get("DGPT_CACHE", str(Path.home() / ".cache" / "diagramgpt")))
VIEWER_URLS = ["https://viewer.diagrams.net/js/viewer-static.min.js",
               "https://raw.githubusercontent.com/jgraph/drawio/dev/src/main/webapp/js/viewer-static.min.js"]
PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8">
<style>body{margin:0;background:#fff} #g{display:inline-block;padding:10px}</style></head>
<body><div id="g"></div></body></html>"""
RENDER_JS = """(xml) => {
  if (window.__viewer) { try { window.__viewer.graph.destroy(); } catch (e) {} window.__viewer = null; }
  const old = document.getElementById('g');
  const host = document.createElement('div');
  host.style.cssText = 'display:inline-block;padding:10px';
  old.replaceWith(host);
  host.id = 'g';
  try {
    const doc = mxUtils.parseXml(xml);
    if (!doc || !doc.documentElement || doc.getElementsByTagName('parsererror').length)
      return 'error: XML does not parse';
    const v = window.__viewer = new GraphViewer(host, doc.documentElement, {nav: false, toolbar: null, lightbox: false, resize: true});
    if (!host.querySelector('svg')) return 'error: no svg';
    const g = v.graph, view = g.view, s = view.scale, t = view.translate, out = {vertices: {}, edges: {}};
    const cells = g.getModel().cells;
    for (const id in cells) {
      const st = view.getState(cells[id]);
      if (!st) continue;
      if (g.getModel().isVertex(cells[id]))
        out.vertices[id] = [st.x / s - t.x, st.y / s - t.y, st.width / s, st.height / s];
      else if (g.getModel().isEdge(cells[id]) && st.absolutePoints)
        out.edges[id] = st.absolutePoints.filter(p => p).map(p => [p.x / s - t.x, p.y / s - t.y]);
    }
    return JSON.stringify(out);
  } catch (e) { return 'error: ' + e.message; }
}"""


def blank_check(png):
    im = Image.open(png).convert("RGB")
    w, h = im.size
    if w < 20 or h < 20:
        return False, {"size": [w, h], "ink": 0.0}
    bg = im.getpixel((0, 0))
    a = np.asarray(im, dtype=np.int16)
    ink = float((np.abs(a - np.array(bg, dtype=np.int16)).sum(axis=2) > 60).mean())
    return ink >= 0.001, {"size": [w, h], "ink": round(ink, 4)}


class Renderer:
    def __init__(self, backend="auto"):
        self.backend, self._pw, self._browser, self._page = backend, None, None, None
        self.cli = shutil.which("drawio") or shutil.which("draw.io")
        if backend == "auto":
            self.backend = "cli" if self.cli else "viewer"
        if self.backend == "cli" and not self.cli:
            raise RuntimeError("draw.io CLI not found on PATH")

    def _viewer_js(self):
        f = CACHE / "viewer-static.min.js"
        if not f.exists():
            CACHE.mkdir(parents=True, exist_ok=True)
            for u in VIEWER_URLS:
                try:
                    urllib.request.urlretrieve(u, f)
                    break
                except Exception:  # noqa: BLE001
                    continue
            else:
                raise RuntimeError("could not download viewer-static.min.js")
        return f

    def _open(self):
        """A fresh page per render: GraphViewer keeps state between diagrams on one page."""
        if self._browser is None:
            from playwright.sync_api import sync_playwright
            self._pw = sync_playwright().start()
            exe = "/opt/pw-browsers/chromium" if Path("/opt/pw-browsers/chromium").is_file() else None
            try:
                self._browser = self._pw.chromium.launch()
            except Exception:  # noqa: BLE001
                self._browser = self._pw.chromium.launch(executable_path=exe)
            self._js = self._viewer_js().read_text(encoding="utf-8")
        self._n = getattr(self, "_n", 0) + 1
        if self._page is not None and self._n % 50:
            return self._page  # reuse; RENDER_JS builds a brand-new host element each time
        if self._page is not None:
            self._page.close()
        self._page = self._browser.new_page(device_scale_factor=1, viewport={"width": 1600, "height": 1200})
        self._page.set_content(PAGE)
        self._page.add_script_tag(content=self._js)
        self._page.wait_for_function("typeof GraphViewer !== 'undefined'", timeout=30000)
        return self._page

    def close(self):
        if self._browser:
            self._browser.close()
        if self._pw:
            self._pw.stop()
        self._page = self._browser = self._pw = None

    def render(self, path, png):
        res = self._render(path, png)
        if res["error"] and self.backend == "viewer" and "does not parse" not in res["error"]:
            self.close()  # a long-lived page can glitch: retry once on a fresh browser
            res = self._render(path, png)
        return res

    def _render(self, path, png):
        path, png = Path(path), Path(png)
        png.parent.mkdir(parents=True, exist_ok=True)
        res = {"file": str(path), "png": str(png), "rendered": False, "nonblank": False, "error": None,
               "backend": self.backend}
        try:
            if self.backend == "cli":
                cmd = [self.cli, "-x", "-f", "png", "-o", str(png), str(path), "--no-sandbox"]
                if sys.platform.startswith("linux") and shutil.which("xvfb-run"):
                    cmd = ["xvfb-run", "-a"] + cmd
                p = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
                if p.returncode != 0 or not png.exists():
                    raise RuntimeError((p.stderr or p.stdout)[-300:])
            else:
                page = self._open()
                xml = path.read_text(encoding="utf-8", errors="replace")
                status = page.evaluate(RENDER_JS, xml)
                if status.startswith("error"):
                    raise RuntimeError(status)
                res["states"] = json.loads(status)
                page.locator("#g").screenshot(path=str(png))
            res["rendered"] = True
            res["nonblank"], res["image"] = blank_check(png)
        except Exception as e:  # noqa: BLE001
            res["error"] = str(e)[:300]
        return res


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--out", default=".")
    ap.add_argument("--backend", default="auto", choices=["auto", "cli", "viewer"])
    a = ap.parse_args(argv)
    r = Renderer(a.backend)
    ok = True
    try:
        for f in a.files:
            res = r.render(f, Path(a.out) / (Path(f).name + ".png"))
            ok &= res["nonblank"]
            res.pop("states", None)
            print(json.dumps(res, ensure_ascii=False))
    finally:
        r.close()
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
