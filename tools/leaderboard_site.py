#!/usr/bin/env python3
"""Build the leaderboard web page from leaderboard/runs/*/ (summary, scores, details per split).

  site/index.html               leaderboard; click a run for its prompts, a prompt for the diagrams + metric breakdown
  site/runs/<dir>/<split>.json  per-prompt rows (scores.<split>.csv) + what each score is made of (details.<split>.json)
  site/keys.<split>.json        reference keys: draw.io XML (tools/key_to_drawio.py) + geometry, per task|lang
  site/runs/<dir>/out/*.drawio  copied by ci_leaderboard.py so the page can show the real draw.io render

Usage: python3 tools/leaderboard_site.py [--runs leaderboard/runs] [-o site/index.html]
"""
import argparse, csv, html, json, sys, tempfile, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import leaderboard  # noqa: E402
from key_to_drawio import key_to_drawio  # noqa: E402
from layout_score import layout_score  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]

PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DiagramGPT leaderboard</title>
<style>
:root{--bg:#fafaf9;--fg:#1c1917;--mut:#78716c;--line:#e7e5e4;--card:#fff;--acc:#2563eb;--good:#15803d;--bad:#b91c1c;--warn:#c2410c;--hl:#a16207;--pur:#7e22ce;
--goodbg:#dcfce7;--badbg:#fee2e2;--warnbg:#ffedd5;--node:#fff;--nodeln:#57534e}
@media(prefers-color-scheme:dark){:root{--bg:#0c0a09;--fg:#f5f5f4;--mut:#a8a29e;--line:#292524;--card:#1c1917;--acc:#60a5fa;--good:#4ade80;--bad:#f87171;--warn:#fb923c;--hl:#facc15;--pur:#c084fc;
--goodbg:#14532d;--badbg:#7f1d1d;--warnbg:#7c2d12;--node:#1c1917;--nodeln:#a8a29e}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
main{max-width:1200px;margin:0 auto;padding:24px 16px 64px}
h1{font-size:22px;margin:0 0 4px;overflow-wrap:anywhere}h2{font-size:16px;margin:28px 0 8px}h3{font-size:14px;margin:0 0 6px}
a{color:var(--acc)}.sub{color:var(--mut);margin:0 0 16px}
.tabs{display:flex;gap:6px;margin:12px 0;flex-wrap:wrap}
.tabs button,.seg button{border:1px solid var(--line);background:var(--card);color:var(--fg);padding:6px 14px;border-radius:999px;cursor:pointer;font:inherit}
.tabs button.on,.seg button.on{background:var(--fg);color:var(--bg);border-color:var(--fg)}
.seg{display:inline-flex;gap:4px}.seg button{padding:3px 10px;font-size:12.5px}
.wrap{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--card)}
table{border-collapse:collapse;width:100%}table.lb{min-width:900px}
th,td{padding:8px 10px;text-align:right;border-bottom:1px solid var(--line);white-space:nowrap}
th{font-weight:600;color:var(--mut);position:sticky;top:0;background:var(--card)}
th[data-k]{cursor:pointer;user-select:none}th[data-k]:hover{color:var(--fg)}td.l,th.l{text-align:left}
tr.go{cursor:pointer}tr.go:hover{background:color-mix(in srgb,var(--acc) 6%,transparent)}
.rank{color:var(--mut);width:28px}.model{font-family:ui-monospace,Menlo,monospace;font-size:12.5px}
.bar{display:inline-block;height:6px;border-radius:3px;background:var(--acc);vertical-align:middle;margin-left:6px;opacity:.75}
.best{font-weight:700}.ctl{color:var(--mut);font-size:12px}
td.g{color:var(--good)}td.b{color:var(--bad)}td.m{color:var(--warn)}
.empty{padding:28px;text-align:center;color:var(--mut)}
footer{margin-top:28px;color:var(--mut);font-size:12.5px}
code,pre{font-family:ui-monospace,Menlo,monospace;font-size:12.5px}
.crumb{margin:0 0 10px;font-size:13px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin:10px 0}
.chip{border:1px solid var(--line);background:var(--card);border-radius:8px;padding:6px 10px;text-decoration:none;color:var(--fg);min-width:86px}
.chip b{display:block;font-size:16px}.chip span{font-size:12px;color:var(--mut)}
.chip.g b{color:var(--good)}.chip.b b{color:var(--bad)}.chip.m b{color:var(--warn)}
.panels{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:12px}
.panel{border:1px solid var(--line);border-radius:10px;background:var(--card);padding:10px;min-width:0}
.panel .hd{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px}
.canvas{overflow:auto;max-height:75vh;border-radius:6px;background:var(--bg)}
.canvas svg{display:block;width:100%;height:auto;min-width:560px}
.canvas .dio{background:#fff;padding:6px}
.legend{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:12.5px;margin:8px 0}
.legend label{display:inline-flex;align-items:center;gap:5px;cursor:pointer}
.sw{display:inline-block;width:12px;height:12px;border-radius:3px;border:2px solid}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:12px;margin-top:12px}
.card{border:1px solid var(--line);border-radius:10px;background:var(--card);padding:12px;min-width:0;scroll-margin-top:12px}
.card .v{float:right;font-weight:700}.card p{margin:4px 0}.card ul{margin:4px 0;padding-left:18px}
.card li{overflow-wrap:anywhere}.note{color:var(--mut);font-size:12.5px}
.ok{color:var(--good)}.no{color:var(--bad)}.ex{color:var(--warn)}
pre.snip{background:var(--bg);border-radius:6px;padding:8px;overflow-x:auto;margin:6px 0;line-height:1.35}
pre.snip .mk{background:var(--badbg);display:inline-block;min-width:100%}
.pen td,.pen th{padding:4px 6px;font-size:12.5px;position:static}
.pbar{display:inline-block;height:8px;background:var(--bad);border-radius:2px;vertical-align:middle}
.mt td,.mt th{padding:3px 6px;font-size:12.5px;white-space:normal;text-align:left;position:static}
.scroll{max-height:260px;overflow:auto}
</style></head><body><main id="app"></main>
<script>
const DATA = __DATA__;
const UPDATED = "__UPDATED__";
const M = [["valid","Valid"],["link_integrity","Links"],["cutoff","Cutoff"],["node_f1","Node F1"],["edge_f1","Edge F1"],["render","Render"],["layout","Layout"]];
const LOWER = new Set(["cutoff"]);
const W = {overlap:25, through:20, crossings:20, space:15, labels:20};
const PEN = {overlap:"Overlapping boxes", through:"Edges through boxes", crossings:"Edge crossings", space:"Wasted space", labels:"Labels wider than box"};
const PENC = {overlap:"var(--bad)", through:"var(--pur)", crossings:"var(--warn)", space:"var(--acc)", labels:"var(--hl)"};
let split = DATA.dev.length || !DATA.test.length ? "dev" : "test";
const sortState = {}, cache = {}, ui = {mode: "match", layers: new Set(Object.keys(W)), view: {}};
const app = document.getElementById("app");
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const num = v => v === "" || v == null ? null : Number(v);
const f = (v, m) => v == null || isNaN(v) ? "–" : (m === "layout" || m === "sec" ? (+v).toFixed(1) : (+v).toFixed(3));
const score = r => ((r.node_f1 || 0) + (r.edge_f1 || 0)) / 2;
const cls = (k, v) => v == null ? "" : k === "layout" ? (v >= 80 ? "g" : v >= 50 ? "m" : "b") : LOWER.has(k) ? (v <= .05 ? "g" : v <= .2 ? "m" : "b") : (v >= .8 ? "g" : v >= .5 ? "m" : "b");
const get = url => cache[url] ??= fetch(url).then(r => { if (!r.ok) throw new Error(r.status); return url.endsWith(".json") ? r.json() : r.text(); });
const runUrl = (dir, sp) => `runs/${encodeURIComponent(dir)}/${sp}.json`;
const enc = s => encodeURIComponent(s);

window.addEventListener("hashchange", route);
function route() {
  const p = location.hash.replace(/^#\/?/, "").split("/").map(decodeURIComponent);
  if (p[0] === "run" && p[1]) { split = p[2] || split; return p[3] ? promptView(p[1], split, p[3], p[4]) : runView(p[1], split); }
  board();
}

// ---------- leaderboard ----------
function board() {
  document.title = "DiagramGPT leaderboard";
  app.innerHTML = `<h1>DiagramGPT leaderboard</h1>
<p class="sub">Local LLMs (&le;16&nbsp;GB) generating BPMN, UML and ArchiMate as draw.io XML. Runs are compared only within a hardware profile.
Ranked by mean of node F1 and edge F1. Click a run to see every prompt behind its scores.</p>
<div class="tabs" id="tabs">${["dev", "test"].map(s => `<button class="${s === split ? "on" : ""}" data-s="${s}">${s === "dev" ? "Dev set" : "Test set"} (${DATA[s].length})</button>`).join("")}</div>
<div id="body"></div>${foot()}`;
  app.querySelectorAll("#tabs button").forEach(b => b.onclick = () => { split = b.dataset.s; board(); });
  const rows = DATA[split], body = document.getElementById("body");
  if (!rows.length) { body.innerHTML = `<div class="wrap"><div class="empty">No ${split} runs yet. Push a <code>runs/&lt;run_id&gt;/</code> folder to your branch.</div></div>`; return; }
  const profs = [...new Set(rows.map(r => r.profile))].sort();
  body.innerHTML = profs.map(p => section(p, rows.filter(r => r.profile === p))).join("");
  body.querySelectorAll("th[data-k]").forEach(th => th.onclick = () => {
    const key = th.closest("table").dataset.p + split, k = th.dataset.k, cur = sortState[key];
    sortState[key] = {k, dir: cur && cur.k === k ? -cur.dir : (LOWER.has(k) ? 1 : -1)}; board();
  });
  body.querySelectorAll("tr[data-dir]").forEach(tr => tr.onclick = () => location.hash = `#/run/${enc(tr.dataset.dir)}/${split}`);
}
function foot() {
  return `<footer>Updated ${UPDATED} &middot; metrics: valid XML, link integrity, cutoff (lower is better), node/edge F1, non-blank render, layout 0&ndash;100 &middot; scored automatically from each pushed <code>runs/&lt;run_id&gt;/</code></footer>`;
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
    return `<tr class="${r.dir ? "go" : ""}" ${r.dir ? `data-dir="${esc(r.dir)}"` : ""}><td class="l rank">${i + 1}</td><td class="l">${r.dir ? `<a href="#/run/${enc(r.dir)}/${split}">${esc(r.run_id)}</a>` : esc(r.run_id)}${ctl ? ' <span class="ctl">control</span>' : ""}</td><td class="l">${esc(r.person)}</td><td class="l model">${esc(r.model)}</td><td class="l">${esc(r.approach)}</td>${cells}<td>${f(r.sec, "sec")}</td><td>${r.n}</td></tr>`;
  }).join("");
  return `<h2>Profile: ${esc(p)}</h2><div class="wrap"><table class="lb" data-p="${esc(p)}"><thead>${head}</thead><tbody>${body}</tbody></table></div>`;
}

// ---------- run: one row per prompt ----------
async function runView(dir, sp) {
  const r = DATA[sp].find(x => x.dir === dir) || {run_id: dir};
  document.title = `${r.run_id} · DiagramGPT`;
  app.innerHTML = `<p class="crumb"><a href="#/">&larr; Leaderboard</a></p><h1>${esc(r.run_id)}</h1>
<p class="sub">${esc(r.person)} · <code>${esc(r.model)}</code> · ${esc(r.approach)} · ${esc(sp)} set · temp ${esc(r.temperature)} seed ${esc(r.seed)} · peak mem ${esc(r.peak_mem_gb ?? "–")} GB · branch ${esc(r.branch)} · scored ${esc(r.scored_at)}</p>
<div class="chips">${M.map(([k, n]) => `<div class="chip ${cls(k, r[k])}"><b>${k === "render" && r.render_checked === false ? "n/c" : f(r[k], k)}</b><span>${n}</span></div>`).join("")}</div>
${byType(r)}<h2>Prompts</h2><p class="note">Click a prompt to see its diagram next to the reference key and how each score was computed.</p><div id="rows" class="wrap"><div class="empty">Loading…</div></div>`;
  let d;
  try { d = await get(runUrl(dir, sp)); } catch (e) { document.getElementById("rows").innerHTML = `<div class="empty">No per-prompt data published for this run yet.</div>`; return; }
  const rows = d.rows;
  document.getElementById("rows").innerHTML = `<table class="lb"><thead><tr><th class="l">Task</th><th class="l">Lang</th><th class="l">Type</th><th class="l">Diff.</th>${M.map(([, n]) => `<th>${n}</th>`).join("")}<th>Sec</th><th class="l">Problem</th></tr></thead><tbody>`
    + rows.map(x => `<tr class="go" data-t="${esc(x.task_id)}" data-l="${esc(x.lang)}"><td class="l"><a href="#/run/${enc(dir)}/${sp}/${enc(x.task_id)}/${enc(x.lang)}">${esc(x.task_id)}</a></td><td class="l">${esc(x.lang)}</td><td class="l">${esc(x.diagram_type)}</td><td class="l">${esc(x.difficulty)}</td>`
      + M.map(([k]) => { const v = num(x[k]); return `<td class="${cls(k, v)}">${k === "render" && d.render_checked === false ? "n/c" : f(v, k)}</td>`; }).join("")
      + `<td>${f(num(x.seconds), "sec")}</td><td class="l ctl">${esc(x.fail_reason)}</td></tr>`).join("") + `</tbody></table>`;
  app.querySelectorAll("tr[data-t]").forEach(tr => tr.onclick = e => { if (e.target.tagName !== "A") location.hash = `#/run/${enc(dir)}/${sp}/${enc(tr.dataset.t)}/${enc(tr.dataset.l)}`; });
}
function byType(r) {
  const types = Object.entries(r.by_type || {});
  if (!types.length) return "";
  const tr = (t, d) => `<tr><td class="l">${esc(t)}</td><td>${d.n}</td>${M.map(([k]) => `<td>${f(d[k], k)}</td>`).join("")}</tr>`;
  return `<h2>By diagram type</h2><div class="wrap"><table class="lb"><thead><tr><th class="l">Diagram type</th><th>n</th>${M.map(([, n]) => `<th>${n}</th>`).join("")}</tr></thead><tbody>`
    + types.map(([t, d]) => tr(t, d)).join("") + Object.entries(r.by_lang || {}).map(([t, d]) => tr("lang: " + t, d)).join("") + `</tbody></table></div>`;
}

// ---------- prompt: diagrams + per-metric explanation ----------
async function promptView(dir, sp, task, lang) {
  const r = DATA[sp].find(x => x.dir === dir) || {run_id: dir};
  const base = `#/run/${enc(dir)}/${sp}`;
  app.innerHTML = `<p class="crumb"><a href="#/">Leaderboard</a> / <a href="${base}">${esc(r.run_id)}</a></p><div class="empty">Loading…</div>`;
  let d, keys;
  try { [d, keys] = await Promise.all([get(runUrl(dir, sp)), get(`keys.${sp}.json`).catch(() => ({}))]); }
  catch (e) { app.innerHTML += `<div class="empty">No per-prompt data for this run.</div>`; return; }
  const row = d.rows.find(x => x.task_id === task && x.lang === lang);
  if (!row) { app.innerHTML += `<div class="empty">Prompt not found.</div>`; return; }
  const det = (d.details || {})[`${task}|${lang}`] || {}, key = keys[`${task}|${lang}`] || null;
  const idx = d.rows.indexOf(row), prev = d.rows[idx - 1], next = d.rows[idx + 1];
  const link = x => `${base}/${enc(x.task_id)}/${enc(x.lang)}`;
  document.title = `${task} (${lang}) · ${r.run_id}`;
  const v = k => num(row[k]);
  app.innerHTML = `<p class="crumb"><a href="#/">Leaderboard</a> / <a href="${base}">${esc(r.run_id)}</a>
 ${prev ? ` · <a href="${link(prev)}">&larr; prev</a>` : ""}${next ? ` · <a href="${link(next)}">next &rarr;</a>` : ""}</p>
<h1>${esc(task)} <span class="ctl">${esc(lang)}</span></h1>
<p class="sub">${esc(row.diagram_type)} · difficulty ${esc(row.difficulty)} · source ${esc(row.source)} · ${f(v("seconds"), "sec")} s · ${esc(row.llm_calls)} LLM call(s) · finish: ${esc(row.finish_reason || "–")}${row.fail_reason ? ` · <span class="no">${esc(row.fail_reason)}</span>` : ""}</p>
<div class="chips">${M.map(([k, n]) => `<a class="chip ${cls(k, v(k))}" href="#m-${k}" data-jump="${k}"><b>${k === "render" && d.render_checked === false ? "n/c" : f(v(k), k)}</b><span>${n}</span></a>`).join("")}</div>
<div class="tabs" id="mode"><button data-m="match">Highlight: node &amp; edge matching</button><button data-m="layout">Highlight: layout problems</button></div>
<div class="legend" id="legend"></div>
<div class="panels"><div class="panel" id="p-out"></div><div class="panel" id="p-key"></div></div>
<div class="cards">${cards(row, det, key, d)}</div>`;
  app.querySelectorAll("a[data-jump]").forEach(a => a.onclick = e => { e.preventDefault(); document.getElementById("m-" + a.dataset.jump).scrollIntoView({behavior: "smooth"}); });
  const xmlUrl = `runs/${enc(dir)}/out/${enc(task)}.${enc(lang)}.drawio`;
  const draw = () => {
    app.querySelectorAll("#mode button").forEach(b => b.classList.toggle("on", b.dataset.m === ui.mode));
    document.getElementById("legend").innerHTML = legend();
    document.querySelectorAll("#legend input").forEach(i => i.onchange = () => { i.checked ? ui.layers.add(i.value) : ui.layers.delete(i.value); draw(); });
    panel("p-out", "Model output", det.layout && det.layout.detail, "out", det, key, () => get(xmlUrl), row);
    panel("p-key", "Reference key", key && key.layout, "key", det, key, async () => key && key.xml, row);
  };
  app.querySelectorAll("#mode button").forEach(b => b.onclick = () => { ui.mode = b.dataset.m; draw(); });
  draw();
}
function legend() {
  const sw = (c, bg) => `<span class="sw" style="border-color:${c};background:${bg || "transparent"}"></span>`;
  if (ui.mode === "match") return `<span>${sw("var(--good)", "var(--goodbg)")}matched</span><span>${sw("var(--bad)", "var(--badbg)")}missing from output (key side)</span><span>${sw("var(--warn)", "var(--warnbg)")}extra in output (no key match)</span><span>${sw("var(--mut)")}not scored (no dgType)</span>`;
  return Object.keys(W).map(k => `<label><input type="checkbox" value="${k}" ${ui.layers.has(k) ? "checked" : ""}>${sw(PENC[k])}${PEN[k]}</label>`).join("");
}
function panel(id, title, geo, side, det, key, xml, row) {
  const el = document.getElementById(id), view = ui.view[side] || "svg";
  el.innerHTML = `<div class="hd"><h3>${title}</h3><div class="seg"><button data-v="svg" class="${view === "svg" ? "on" : ""}">Scored geometry</button><button data-v="dio" class="${view === "dio" ? "on" : ""}">draw.io render</button></div></div><div class="canvas"></div>`;
  el.querySelectorAll(".seg button").forEach(b => b.onclick = () => { ui.view[side] = b.dataset.v; panel(id, title, geo, side, det, key, xml, row); });
  const c = el.querySelector(".canvas");
  if (view === "dio") return dio(c, xml);
  if (!geo) {
    const why = side === "key" ? "Reference key not available." : row.fail_reason ? `No diagram to show: ${row.fail_reason}.` : (det.layout && det.layout.error) ? `No usable geometry (${det.layout.error}).` : "No geometry recorded.";
    c.innerHTML = `<div class="empty">${esc(why)}</div>`; return;
  }
  c.innerHTML = svg(geo, side, det, key);
}
let dioLoad;
function dio(c, xml) {
  c.innerHTML = `<div class="empty">Loading draw.io viewer…</div>`;
  dioLoad ??= new Promise((ok, no) => { const s = document.createElement("script"); s.src = "https://viewer.diagrams.net/js/viewer-static.min.js"; s.onload = ok; s.onerror = no; document.head.appendChild(s); });
  Promise.all([dioLoad, xml()]).then(([, x]) => {
    if (!x) throw new Error("no XML");
    const doc = mxUtils.parseXml(x);
    if (!doc || !doc.documentElement || doc.getElementsByTagName("parsererror").length) { c.innerHTML = `<div class="empty">This file is not well-formed XML, so draw.io cannot draw it. See the Valid card below.</div>`; return; }
    c.innerHTML = `<div class="dio"></div>`;
    new GraphViewer(c.firstChild, doc.documentElement, {nav: true, toolbar: "zoom layers", lightbox: false, resize: true});
  }).catch(() => { c.innerHTML = `<div class="empty">Could not load the draw.io file or viewer.</div>`; });
}

// SVG redraw of the geometry the scorer used, with the findings on top
function svg(g, side, det, key) {
  const nm = det.node_map || {}, em = det.edge_map || {};
  const outMatched = new Set(Object.values(nm)), outEdgeMatched = new Set(Object.values(em));
  const typed = new Set(((det.graph || {}).nodes || []).map(n => n.id)), typedE = new Set(((det.graph || {}).edges || []).map(e => e.id));
  const L = side === "out" && ui.mode === "layout", on = k => L && ui.layers.has(k);
  const over = new Set(g.overlap || []), labs = new Set(g.labels || []);
  const thr = new Map((g.through || []).map(([e, n]) => [e, n])), thrN = new Set((g.through || []).map(x => x[1]));
  let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
  const grow = (x, y) => { x0 = Math.min(x0, x); y0 = Math.min(y0, y); x1 = Math.max(x1, x); y1 = Math.max(y1, y); };
  g.nodes.forEach(n => { grow(n.r[0], n.r[1]); grow(n.r[0] + n.r[2], n.r[1] + n.r[3]); });
  g.edges.forEach(e => e.pts.forEach(p => grow(p[0], p[1])));
  const pad = 24, w = Math.max(40, x1 - x0 + 2 * pad), h = Math.max(40, y1 - y0 + 2 * pad);
  const nodeCol = n => {
    if (ui.mode === "match") {
      if (side === "key") return n.id in nm ? ["var(--good)", "var(--goodbg)"] : ["var(--bad)", "var(--badbg)"];
      if (!typed.has(n.id)) return ["var(--mut)", "var(--node)"];
      return outMatched.has(n.id) ? ["var(--good)", "var(--goodbg)"] : ["var(--warn)", "var(--warnbg)"];
    }
    if (on("overlap") && over.has(n.id)) return ["var(--bad)", "var(--badbg)"];
    return ["var(--nodeln)", "var(--node)"];
  };
  const edgeCol = e => {
    if (ui.mode === "match") {
      if (side === "key") return e.id in em ? "var(--good)" : "var(--bad)";
      if (!typedE.has(e.id)) return "var(--mut)";
      return outEdgeMatched.has(e.id) ? "var(--good)" : "var(--warn)";
    }
    return on("through") && thr.has(e.id) ? "var(--pur)" : "var(--nodeln)";
  };
  const shape = (n, st, fill, sw) => {
    const [x, y, ww, hh] = n.r, t = n.type || "";
    if (/Event$|^(initialNode|activityFinal|flowFinal|initialState|finalState|junction|Junction|history|useCase|providedInterface)$/.test(t))
      return `<ellipse cx="${x + ww / 2}" cy="${y + hh / 2}" rx="${ww / 2}" ry="${hh / 2}" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
    if (/Gateway$|^(decision|merge|choice)$/.test(t))
      return `<polygon points="${x + ww / 2},${y} ${x + ww},${y + hh / 2} ${x + ww / 2},${y + hh} ${x},${y + hh / 2}" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
    return `<rect x="${x}" y="${y}" width="${ww}" height="${hh}" rx="4" fill="${fill}" stroke="${st}" stroke-width="${sw}"/>`;
  };
  const text = n => {
    if (!n.label) return "";
    const [x, y, ww, hh] = n.r;
    if (n.container) return `<text x="${x + 6}" y="${y + 14}" font-size="11" font-weight="600" fill="var(--fg)">${esc(n.label.slice(0, 60))}</text>`;
    const per = Math.max(4, Math.floor(ww / 7)), words = n.label.split(" "), lines = [];
    let cur = "";
    for (const wd of words) { if (cur && (cur + " " + wd).length > per) { lines.push(cur); cur = wd; } else cur = cur ? cur + " " + wd : wd; }
    if (cur) lines.push(cur);
    const ls = lines.slice(0, 6), outside = /Event$|Gateway$|^(actor|initialNode|activityFinal|flowFinal|initialState|finalState|choice|junction|history|Junction|decision|merge|fork|join|port)$/.test(n.type || "");
    const cy = outside ? y + hh + 12 : y + hh / 2 - (ls.length - 1) * 6.5 + 4;
    return `<text font-size="11" text-anchor="middle" fill="var(--fg)">${ls.map((l, i) => `<tspan x="${x + ww / 2}" y="${cy + i * 13}">${esc(l)}</tspan>`).join("")}</text>`;
  };
  const conts = g.nodes.filter(n => n.container).sort((a, b) => b.r[2] * b.r[3] - a.r[2] * a.r[3]), leaves = g.nodes.filter(n => !n.container);
  let s = `<svg viewBox="${x0 - pad} ${y0 - pad} ${w} ${h}" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif" role="img" aria-label="${side === "out" ? "model output" : "reference key"} diagram">
<defs>${["nodeln", "good", "bad", "warn", "pur", "mut"].map(c => `<marker id="a-${side}-${c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="var(--${c})"/></marker>`).join("")}</defs>`;
  if (on("space") && g.bbox) { const [a, b, c, d] = g.bbox; s += `<rect x="${a}" y="${b}" width="${c - a}" height="${d - b}" fill="color-mix(in srgb,var(--acc) 7%,transparent)" stroke="var(--acc)" stroke-dasharray="6 4"/>`; }
  conts.forEach(n => { const [st] = nodeCol(n); s += `<g><title>${esc(n.type)}: ${esc(n.label)}</title><rect x="${n.r[0]}" y="${n.r[1]}" width="${n.r[2]}" height="${n.r[3]}" fill="none" stroke="${ui.mode === "match" ? st : "var(--line)"}" stroke-dasharray="5 3" stroke-width="1.5"/>${text(n)}</g>`; });
  let ls = "", es = "";
  leaves.forEach(n => { const [st, fill] = nodeCol(n), hot = st !== "var(--nodeln)";
    ls += `<g><title>${esc(n.type)} ${esc(n.id)}: ${esc(n.label)}</title>${shape(n, st, fill, hot ? 2.2 : 1.2)}${text(n)}`;
    if (on("through") && thrN.has(n.id)) ls += `<rect x="${n.r[0] - 4}" y="${n.r[1] - 4}" width="${n.r[2] + 8}" height="${n.r[3] + 8}" rx="6" fill="none" stroke="var(--pur)" stroke-width="2" stroke-dasharray="3 3"/>`;
    if (on("labels") && labs.has(n.id)) ls += `<rect x="${n.r[0] - 2}" y="${n.r[1] - 2}" width="${n.r[2] + 4}" height="${n.r[3] + 4}" rx="5" fill="none" stroke="var(--hl)" stroke-width="3"/>`;
    ls += `</g>`; });
  g.edges.forEach(e => { const c = edgeCol(e), m = c.match(/--(\w+)/)[1];
    es += `<polyline points="${e.pts.map(p => p.join(",")).join(" ")}" fill="none" stroke="${c}" stroke-width="${c === "var(--nodeln)" ? 1.2 : 2.2}" ${on("through") && thr.has(e.id) ? 'stroke-dasharray="6 3"' : ""} marker-end="url(#a-${side}-${m})"><title>edge ${esc(e.id)}${thr.has(e.id) && L ? " passes through " + esc(thr.get(e.id)) : ""}</title></polyline>`; });
  s += L ? ls + es : es + ls;  // layout view: edges on top so edges through boxes show
  if (on("crossings")) (g.crossings || []).forEach(([a, b, p]) => s += `<circle cx="${p[0]}" cy="${p[1]}" r="7" fill="none" stroke="var(--warn)" stroke-width="2.5"><title>edges ${esc(a)} and ${esc(b)} cross</title></circle>`);
  return s + `</svg>`;
}

function cards(row, det, key, d) {
  const v = k => num(row[k]), V = det.validate || {}, card = (k, title, body) => `<section class="card" id="m-${k}"><h3>${title}<span class="v ${cls(k, v(k))}">${k === "render" && d.render_checked === false ? "n/c" : f(v(k), k)}</span></h3>${body}</section>`;
  const early = !det.validate ? `<p class="no">Not checked: ${esc(row.fail_reason || "no output")}.</p>` : "";
  const list = (xs, c = "") => xs && xs.length ? `<ul>${xs.map(x => `<li class="${c}">${esc(x)}</li>`).join("")}</ul>` : "";
  const snip = V.snippet ? `<pre class="snip">${V.snippet.lines.map((l, i) => { const n = V.snippet.from + i; return `<span class="${n === V.snippet.mark ? "mk" : ""}">${String(n).padStart(4)}  ${esc(l)}</span>`; }).join("\n")}</pre>` : "";
  const out = [];
  out.push(card("valid", "Valid XML", early || (v("valid") ? `<p class="ok">Parses and matches <code>schema/drawio.xsd</code>.</p>` :
    `<p>${V.parse_error ? "The file is not well-formed XML:" : V.compressed ? "The diagram is compressed:" : "The file parses but breaks the draw.io schema:"}</p>${list(V.xsd_errors, "no")}${V.cutoff_reasons && V.cutoff_reasons.length ? "" : snip}`)));
  out.push(card("link_integrity", "Link integrity", early || (V.parse_error ? `<p class="no">Not checked: the file does not parse.</p>` : v("link_integrity") ? `<p class="ok">Every edge's source and target is an existing vertex.</p>` :
    `<p>Edges point at cells that don't exist:</p><ul>${(V.dangling || []).map(x => { const [e, rest] = x.split("."), [end, tgt] = (rest || "").split("="); return `<li class="no">edge <code>${esc(e)}</code> ${esc(end)} → <code>${esc(tgt)}</code></li>`; }).join("")}</ul>`)
    + (V.dgtype_problems && V.dgtype_problems.length ? `<p class="note">dgType problems (not scored here):</p><div class="scroll">${list(V.dgtype_problems.slice(0, 30))}</div>` : "")));
  const cut = [];
  if (row.fail_reason === "missing output") cut.push("No output file, counted as cut off.");
  (V.cutoff_reasons || []).forEach(x => cut.push(x));
  if (row.finish_reason === "length") cut.push("finish_reason = length: the model hit its token limit.");
  out.push(card("cutoff", "Cutoff <span class=\"note\">(lower is better)</span>", cut.length ? `${list(cut, "no")}${V.cutoff_reasons && V.cutoff_reasons.length ? snip : ""}` : `<p class="ok">Complete file, no placeholders, not stopped by the token limit.</p>`));
  out.push(matchCard("node", row, det, key, card));
  out.push(matchCard("edge", row, det, key, card));
  const R = det.render;
  out.push(card("render", "Non-blank render", d.render_checked === false ? `<p class="note">Rendering was not checked for this run.</p>` : !R ? (early || `<p class="no">Not rendered: ${esc(row.fail_reason)}</p>`) :
    R.nonblank ? `<p class="ok">draw.io drew a non-blank image.</p>` : `<p class="no">${esc(R.error || "draw.io drew a blank image.")}</p>`));
  out.push(layoutCard(row, det, card));
  return out.join("");
}
function matchCard(kind, row, det, key, card) {
  const k = kind + "_f1", title = kind === "node" ? "Node F1" : "Edge F1";
  if (!det.graph) return card(k, title, `<p class="no">Not scored: ${esc(row.fail_reason || "no graph")}.</p>`);
  const P = num(row[kind + "_p"]), R = num(row[kind + "_r"]);
  const on = det.graph.nodes, oe = det.graph.edges, nm = det.node_map || {}, em = det.edge_map || {};
  const kn = key ? key.nodes : [], ke = key ? key.edges : [];
  const oN = Object.fromEntries(on.map(n => [n.id, n])), kN = Object.fromEntries(kn.map(n => [n.id, n]));
  const nl = (n, id) => n ? `${esc(n.label || "(unlabelled)")} <span class="note">${esc(n.type)}</span>` : `<code>${esc(id)}</code>`;
  const nn = (N, id) => N[id] ? N[id].label || N[id].type : id;
  const el = (e, N) => `${esc(nn(N, e.source))} → ${esc(nn(N, e.target))} <span class="note">${esc(e.type)}</span>`;
  let pairs, miss, extra, nOut, nKey;
  if (kind === "node") {
    const used = new Set(Object.values(nm));
    pairs = Object.entries(nm).map(([a, b]) => [nl(kN[a], a), nl(oN[b], b)]);
    miss = kn.filter(n => !(n.id in nm)).map(n => nl(n, n.id));
    extra = on.filter(n => !used.has(n.id)).map(n => nl(n, n.id));
    nOut = on.length; nKey = kn.length || num(row.n_key_nodes);
  } else {
    const used = new Set(Object.values(em)), oE = Object.fromEntries(oe.map(e => [e.id, e])), kE = Object.fromEntries(ke.map(e => [e.id, e]));
    pairs = Object.entries(em).map(([a, b]) => [kE[a] ? el(kE[a], kN) : esc(a), oE[b] ? el(oE[b], oN) : esc(b)]);
    miss = ke.filter(e => !(e.id in em)).map(e => el(e, kN));
    extra = oe.filter(e => !used.has(e.id)).map(e => el(e, oN));
    nOut = oe.length; nKey = ke.length;
  }
  const tp = pairs.length;
  return card(k, title, `<p>precision ${tp}/${nOut} = ${f(P, k)} · recall ${tp}/${nKey} = ${f(R, k)} · F1 = 2PR/(P+R)</p>
<p class="note">${kind === "node" ? "Nodes match one-to-one within the same dgType when the label is similar enough (fuzzy or multilingual embedding, ≥ 0.7); unlabelled ones by their matched neighbours." : "An edge matches when its type is equal and both ends are matched nodes."}</p>
${tp ? `<details open><summary class="ok">${tp} matched</summary><div class="scroll"><table class="mt"><tr><th>key</th><th>output</th></tr>${pairs.map(([a, b]) => `<tr><td>${a}</td><td>${b}</td></tr>`).join("")}</table></div></details>` : ""}
${miss.length ? `<details ${tp ? "" : "open"}><summary class="no">${miss.length} missing (in key, not in output)</summary><div class="scroll"><ul>${miss.map(x => `<li>${x}</li>`).join("")}</ul></div></details>` : ""}
${extra.length ? `<details><summary class="ex">${extra.length} extra (in output, no key match)</summary><div class="scroll"><ul>${extra.map(x => `<li>${x}</li>`).join("")}</ul></div></details>` : ""}`);
}
function layoutCard(row, det, card) {
  const Ld = det.layout;
  if (!Ld) return card("layout", "Layout", `<p class="no">Not scored: ${esc(row.fail_reason || "no output")}.</p>`);
  if (Ld.error) return card("layout", "Layout", `<p class="no">Scores 0: ${esc(Ld.error)}.</p>`);
  const p = Ld.pen || {}, c = Ld.counts || {}, g = Ld.detail || {};
  const n = {overlap: `${c.overlapping_nodes} boxes overlap another`, through: `${c.edges_through_nodes} of ${(g.edges || []).length} edges cross a box`,
    crossings: g.seq ? "not counted for sequence diagrams" : `${c.crossings} crossings`, space: `boxes fill ${(c.density * 100).toFixed(1)}% of the bounding box (10% target)`,
    labels: `${c.labels_overflow} labels overflow`};
  return card("layout", "Layout", `<p>100 − Σ weight × penalty share = <b>${f(num(row.layout), "layout")}</b>. Toggle a row to highlight it on the output.</p>
<table class="pen"><tr><th class="l">penalty</th><th>weight × share</th><th>−pts</th><th class="l"></th></tr>${Object.keys(W).map(k => `<tr><td class="l"><label><input type="checkbox" data-pen="${k}" ${ui.layers.has(k) ? "checked" : ""}> <span style="color:${PENC[k]}">●</span> ${PEN[k]}</label><div class="note">${n[k]}</div></td><td>${W[k]} × ${f(p[k], "")}</td><td>${(W[k] * (p[k] || 0)).toFixed(1)}</td><td class="l"><span class="pbar" style="width:${Math.round((p[k] || 0) * 40)}px"></span></td></tr>`).join("")}</table>
<p class="note">Labels are estimated at 7 px per character and 16 px per line. Edges use the routes draw.io drew when rendering was on.</p>`);
}
document.addEventListener("change", e => {
  const k = e.target.dataset && e.target.dataset.pen;
  if (!k) return;
  e.target.checked ? ui.layers.add(k) : ui.layers.delete(k);
  ui.mode = "layout";
  document.querySelector('#mode button[data-m="layout"]').click();
});
route();
</script></body></html>
"""


def _keys(split, prompts):
    """Reference key per task|lang: draw.io XML from key_to_drawio + the geometry layout_score reads from it."""
    base = ROOT / ("data/tasks" if split == "test" else "data/dev")
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        for task, lang in sorted(prompts):
            kf = base / task / "key.json"
            if not kf.exists():
                continue
            key = json.loads(kf.read_text())
            xml = key_to_drawio(key, lang)
            p = Path(tmp) / "k.drawio"
            p.write_text(xml)
            lab = lambda n: (n.get("label_id") if lang == "id" and n.get("label_id") is not None else n.get("label")) or ""  # noqa: E731
            out[f"{task}|{lang}"] = {
                "xml": xml, "layout": layout_score(p, key["diagram_type"]).get("detail"),
                "nodes": [{"id": n["id"], "type": n["type"], "label": lab(n)} for n in key["nodes"]],
                "edges": [{k: e.get(k) for k in ("id", "type", "source", "target")} for e in key["edges"]]}
    return out


def write(runs_dir, out):
    runs_dir, out = Path(runs_dir), Path(out)
    site = out.parent
    site.mkdir(parents=True, exist_ok=True)
    data = {}
    for s in ("dev", "test"):
        dirs, prompts = {}, set()
        for f in sorted(runs_dir.glob(f"*/summary.{s}.json")):
            sm = json.loads(f.read_text())
            dirs[(sm.get("run", {}).get("run_id", f.parent.name), sm.get("branch", ""))] = f.parent.name
            sc = f.parent / f"scores.{s}.csv"
            if not sc.exists():
                continue
            rows = list(csv.DictReader(sc.open()))
            prompts |= {(r["task_id"], r["lang"]) for r in rows}
            df = f.parent / f"details.{s}.json"
            det = json.loads(df.read_text()) if df.exists() else {}
            (site / "runs" / f.parent.name).mkdir(parents=True, exist_ok=True)
            (site / "runs" / f.parent.name / f"{s}.json").write_text(json.dumps(
                {"rows": rows, "details": det, "render_checked": sm.get("render_checked", True)},
                ensure_ascii=False, separators=(",", ":")))
        data[s] = [{k: v for k, v in r.items() if not k.startswith("_")} for r in leaderboard.collect(s, runs_dir)]
        for r in data[s]:
            r["dir"] = None if r["seed"] == "*" else dirs.get((r["run_id"], r["branch"]))  # "mean of seeds" has no folder
        if prompts:
            (site / f"keys.{s}.json").write_text(json.dumps(_keys(s, prompts), ensure_ascii=False, separators=(",", ":")))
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
