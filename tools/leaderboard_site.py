#!/usr/bin/env python3
"""Build the leaderboard web page (one static HTML file, data embedded) from leaderboard/runs/*/summary.*.json.

Usage: python3 tools/leaderboard_site.py [--runs leaderboard/runs] [-o site/index.html]
"""
import argparse, html, json, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaderboard  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DiagramGPT leaderboard</title>
<style>
:root{--bg:#fafaf9;--fg:#1c1917;--mut:#78716c;--line:#e7e5e4;--card:#fff;--acc:#2563eb;--good:#15803d;--bad:#b91c1c}
@media(prefers-color-scheme:dark){:root{--bg:#0c0a09;--fg:#f5f5f4;--mut:#a8a29e;--line:#292524;--card:#1c1917;--acc:#60a5fa;--good:#4ade80;--bad:#f87171}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
main{max-width:1200px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:22px;margin:0 0 4px}h2{font-size:16px;margin:28px 0 8px}
.sub{color:var(--mut);margin:0 0 16px}
.tabs{display:flex;gap:6px;margin:12px 0}
.tabs button{border:1px solid var(--line);background:var(--card);color:var(--fg);padding:6px 14px;border-radius:999px;cursor:pointer;font:inherit}
.tabs button.on{background:var(--fg);color:var(--bg);border-color:var(--fg)}
.wrap{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--card)}
table{border-collapse:collapse;width:100%;min-width:900px}
th,td{padding:8px 10px;text-align:right;border-bottom:1px solid var(--line);white-space:nowrap}
th{font-weight:600;color:var(--mut);cursor:pointer;user-select:none;position:sticky;top:0;background:var(--card)}
th:hover{color:var(--fg)}td.l,th.l{text-align:left}
tbody tr.run{cursor:pointer}tbody tr.run:hover{background:color-mix(in srgb,var(--acc) 6%,transparent)}
.rank{color:var(--mut);width:28px}.model{font-family:ui-monospace,Menlo,monospace;font-size:12.5px}
.bar{display:inline-block;height:6px;border-radius:3px;background:var(--acc);vertical-align:middle;margin-left:6px;opacity:.75}
.best{font-weight:700}.ctl{color:var(--mut);font-size:12px}
tr.detail td{background:var(--bg);text-align:left;padding:10px 14px}
tr.detail table{min-width:0;width:auto}tr.detail th,tr.detail td{padding:4px 10px;border:none;background:transparent}
.empty{padding:28px;text-align:center;color:var(--mut)}
footer{margin-top:28px;color:var(--mut);font-size:12.5px}
code{font-family:ui-monospace,Menlo,monospace;font-size:12.5px}
</style></head><body><main>
<h1>DiagramGPT leaderboard</h1>
<p class="sub">Local LLMs (&le;16&nbsp;GB) generating BPMN, UML and ArchiMate as draw.io XML. Runs are compared only within a hardware profile.
Ranked by mean of node F1 and edge F1. Click a run for its scores per diagram type.</p>
<div class="tabs" id="tabs"></div>
<div id="body"></div>
<footer>Updated __UPDATED__ &middot; metrics: valid XML, link integrity, cutoff (lower is better), node/edge F1, non-blank render, layout 0&ndash;100 &middot; scored automatically from each pushed <code>runs/&lt;run_id&gt;/</code></footer>
</main>
<script>
const DATA = __DATA__;
const M = [["valid","Valid"],["link_integrity","Links"],["cutoff","Cutoff"],["node_f1","Node F1"],["edge_f1","Edge F1"],["render","Render"],["layout","Layout"]];
const LOWER = new Set(["cutoff"]);
let split = DATA.dev.length || !DATA.test.length ? "dev" : "test";
const sortState = {};
const esc = s => String(s ?? "").replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const f = (v, m) => v == null ? "–" : (m === "layout" ? v.toFixed(1) : v.toFixed(3));
const score = r => ((r.node_f1 || 0) + (r.edge_f1 || 0)) / 2;
function tabs() {
  const t = document.getElementById("tabs");
  t.innerHTML = ["dev", "test"].map(s => `<button class="${s === split ? "on" : ""}" data-s="${s}">${s === "dev" ? "Dev set" : "Test set"} (${DATA[s].length})</button>`).join("");
  t.querySelectorAll("button").forEach(b => b.onclick = () => { split = b.dataset.s; render(); });
}
function render() {
  tabs();
  const rows = DATA[split];
  const body = document.getElementById("body");
  if (!rows.length) { body.innerHTML = `<div class="wrap"><div class="empty">No ${split} runs yet. Push a <code>runs/&lt;run_id&gt;/</code> folder to your branch.</div></div>`; return; }
  const profs = [...new Set(rows.map(r => r.profile))].sort();
  body.innerHTML = profs.map(p => section(p, rows.filter(r => r.profile === p))).join("");
  body.querySelectorAll("th[data-k]").forEach(th => th.onclick = () => {
    const key = th.closest("table").dataset.p + split, k = th.dataset.k, cur = sortState[key];
    sortState[key] = {k, dir: cur && cur.k === k ? -cur.dir : (LOWER.has(k) ? 1 : -1)}; render();
  });
  body.querySelectorAll("tr.run").forEach(tr => tr.onclick = () => {
    const d = tr.nextElementSibling; d.hidden = !d.hidden;
  });
}
function section(p, rs) {
  const st = sortState[p + split];
  rs = [...rs].sort(st ? (a, b) => ((a[st.k] ?? -1) > (b[st.k] ?? -1) ? 1 : -1) * st.dir : (a, b) => score(b) - score(a));
  const best = {};
  M.forEach(([k]) => { const v = rs.map(r => r[k]).filter(x => x != null); best[k] = v.length ? (LOWER.has(k) ? Math.min(...v) : Math.max(...v)) : null; });
  const head = `<tr><th class="l rank">#</th><th class="l" data-k="run_id">Run</th><th class="l" data-k="person">Who</th><th class="l" data-k="model">Model</th><th class="l" data-k="approach">Approach</th>`
    + M.map(([k, n]) => `<th data-k="${k}">${n}</th>`).join("") + `<th data-k="sec">Sec/prompt</th><th data-k="n">n</th></tr>`;
  const body = rs.map((r, i) => {
    const ctl = String(r.approach || "").startsWith("control:");
    const cells = M.map(([k]) => {
      const v = r[k], isBest = v != null && v === best[k] && rs.length > 1;
      const bar = (k === "node_f1" || k === "edge_f1") && v != null ? `<span class="bar" style="width:${Math.round(v * 40)}px"></span>` : "";
      return `<td class="${isBest ? "best" : ""}">${k === "render" && !r.render_checked ? "n/c" : f(v, k)}${bar}</td>`;
    }).join("");
    const types = Object.entries(r.by_type || {});
    const det = types.length ? `<table><tr><th class="l">Diagram type</th><th>n</th>${M.map(([, n]) => `<th>${n}</th>`).join("")}</tr>`
      + types.map(([t, d]) => `<tr><td class="l">${esc(t)}</td><td>${d.n}</td>${M.map(([k]) => `<td>${f(d[k], k)}</td>`).join("")}</tr>`).join("")
      + Object.entries(r.by_lang || {}).map(([t, d]) => `<tr><td class="l">lang: ${esc(t)}</td><td>${d.n}</td>${M.map(([k]) => `<td>${f(d[k], k)}</td>`).join("")}</tr>`).join("")
      + `</table><div class="ctl" style="margin-top:6px">branch ${esc(r.branch)} · temp ${esc(r.temperature)} seed ${esc(r.seed)} · peak mem ${r.peak_mem_gb ?? "–"} GB · failed ${r.failed} · scored ${esc(r.scored_at)}</div>` : "";
    return `<tr class="run"><td class="l rank">${i + 1}</td><td class="l">${esc(r.run_id)}${ctl ? ' <span class="ctl">control</span>' : ""}</td><td class="l">${esc(r.person)}</td><td class="l model">${esc(r.model)}</td><td class="l">${esc(r.approach)}</td>${cells}<td>${f(r.sec, "layout")}</td><td>${r.n}</td></tr>`
      + `<tr class="detail" hidden><td colspan="${M.length + 7}">${det}</td></tr>`;
  }).join("");
  return `<h2>Profile: ${esc(p)}</h2><div class="wrap"><table data-p="${esc(p)}"><thead>${head}</thead><tbody>${body}</tbody></table></div>`;
}
render();
</script></body></html>
"""


def write(runs_dir, out):
    data = {s: [{k: v for k, v in r.items() if not k.startswith("_")} for r in leaderboard.collect(s, runs_dir)]
            for s in ("dev", "test")}
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    js = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    out.write_text(PAGE.replace("__DATA__", js).replace("__UPDATED__",
                                                         html.escape(time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()))))
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default=str(ROOT / "leaderboard" / "runs"))
    ap.add_argument("-o", "--out", default=str(ROOT / "site" / "index.html"))
    a = ap.parse_args()
    print(write(a.runs, a.out))
