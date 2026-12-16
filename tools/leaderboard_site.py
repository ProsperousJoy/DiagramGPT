#!/usr/bin/env python3
"""Write the leaderboard web page (site/) from leaderboard/runs/<run>/summary|scores|details.<split>.*.

  site/index.html                        leaderboard, run pages, prompt pages, about (one static page, hash routes)
  site/runs/<run>/details.<split>.json   per prompt: what paired, missed or was added, failed rules, the output's graph
  site/refs/<key>.json                   each answer key's drawn graph (read from the reference XML), for the comparison

The prompt page draws the answer key and the model output side by side from the positions in their XML (UML files
carry none, so UML is laid out by rank), marking missed elements on the key and added ones on the output.
"""
import csv
import hashlib
import json
import shutil
import sys
import time
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
METRICS = ["match", "element_f1", "relation_f1", "nesting_f1", "layout_match", "syntax", "valid", "cutoff"]
REPO = "https://github.com/ProsperousJoy/DiagramGPT/blob/main/"


def _num(v):
    try:
        return None if v in (None, "", "None") else round(float(v), 4)
    except ValueError:
        return None


def _refkey(ref):
    return hashlib.sha1(json.dumps(ref, sort_keys=True).encode()).hexdigest()[:16]


def _slim(det):
    r, s, m = det.get("readable") or {}, det.get("syntax") or {}, det.get("match") or {}
    return {"r": {k: v[:300] for k, v in r.items()},
            "s": {"schema": s.get("schema"), "rules": s.get("rules"), "errors": s.get("schema_errors", [])[:20],
                  "summary": s.get("rules_summary", {}), "failed": s.get("failed", [])[:80]},
            "pe": det.get("parse_error"), "og": det.get("output_graph"), "nm": m.get("node_map", {}),
            "em": m.get("edge_map", {}), "ref": det.get("reference")}


def write(runs_dir, out):
    from xmlscore.score import load_tasks, _ref, _without
    out = Path(out)
    site = out.parent
    tasks = load_tasks()
    import archi_picture
    import uml_picture
    data, used, refs, pictures, archi_outputs = {}, set(), {}, [], []
    for split in ("test", "dev"):
        runs = []
        for d in sorted(Path(runs_dir).glob("*")):
            sf = d / f"summary.{split}.json"
            if not sf.exists():
                continue
            s = json.loads(sf.read_text())
            rows = []
            cf = d / f"scores.{split}.csv"
            if cf.exists():
                with open(cf) as f:
                    for r in csv.DictReader(f):
                        rows.append([r["task_id"], r["lang"], r.get("fail_reason", "")] + [_num(r.get(m)) for m in METRICS])
                        used.add(r["task_id"])
            df = d / f"details.{split}.json"
            if df.exists():
                det = {}
                for k, v in json.loads(df.read_text()).items():
                    sl = _slim(v)
                    tid0 = k.split("|", 1)[0]
                    if not sl["ref"] and tasks.get(tid0, {}).get("references"):
                        sl["ref"] = tasks[tid0]["references"][0]  # output did not parse: still show the answer key
                    if sl["ref"]:
                        rk = _refkey(sl["ref"])
                        refs.setdefault(rk, (k.split("|")[0], sl["ref"]))
                        sl["rk"] = rk
                    det[k] = sl
                    tid, lang = k.split("|", 1)
                    if tasks.get(tid, {}).get("language") == "archimate":
                        archi_outputs.append((site / "runs" / d.name / "out" / f"{tid}.{lang}.xml",
                                              site / "runs" / d.name / "pic" / f"{tid}.{lang}.png", d.name, k))
                    kind = (tasks.get(tid, {}).get("category") or "").removeprefix("uml-")
                    if sl.get("og") and sl["ref"] and sl["ref"].get("plantuml") and kind:
                        text = uml_picture.to_plantuml(sl["og"], kind)
                        if text:
                            f = site / "runs" / d.name / "pic" / f"{tid}.{lang}.puml"
                            f.parent.mkdir(parents=True, exist_ok=True)
                            f.write_text(text, encoding="utf-8")
                            pictures.append(f)
                p = site / "runs" / d.name / f"details.{split}.json"
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(json.dumps(det, ensure_ascii=False, separators=(",", ":")))
            runs.append({"dir": d.name, "run": s.get("run", {}), "overall": s.get("overall", {}),
                         "lang": {k: {m: v.get(m) for m in METRICS + ["n"]} for k, v in s.get("by_language", {}).items()},
                         "branch": s.get("branch", ""), "scored_at": s.get("scored_at", ""), "rows": rows})
        if runs:
            data[split] = runs
    (site / "refs").mkdir(parents=True, exist_ok=True)
    for rk, (tid, ref) in refs.items():
        try:
            g = _without(_ref(tasks[tid]["language"], ref.get("file"), ref.get("view"), ref.get("notation"),
                              ref.get("diagram"), ref.get("plantuml"), ref.get("kind")), ref.get("exclude"))
            rd = lambda b: [round(v, 1) for v in b] if b else None  # noqa: E731
            graph = {"nodes": {i: [n["type"], n["label"], rd(n.get("bounds"))] for i, n in g.nodes.items()},
                     "edges": [[e["id"], e["type"], e["source"], e["target"], e["label"]] for e in g.edges],
                     "nesting": sorted([list(x) for x in g.nesting])}
        except Exception as e:  # noqa: BLE001
            graph = {"error": str(e)[:200]}
        (site / "refs" / f"{rk}.json").write_text(json.dumps(graph, ensure_ascii=False, separators=(",", ":")))
        lang_of = tasks.get(tid, {}).get("language")
        if lang_of == "bpmn" and ref.get("file"):  # for bpmn-js to draw in the page from the file's own DI
            shutil.copy(ROOT / ref["file"], site / "refs" / f"{rk}.bpmn")
        if lang_of == "archimate" and ref.get("file"):  # Archi draws the view from the exchange file
            png = archi_picture.views(ROOT / ref["file"]).get(ref.get("view"))
            if png:
                shutil.copy(png, site / "refs" / f"{rk}.png")
        if ref.get("plantuml"):  # the answer key's own PlantUML file, unchanged, for PlantUML to draw
            f = site / "refs" / f"{rk}.puml"
            f.write_text((ROOT / ref["plantuml"]).read_text(encoding="utf-8", errors="replace"), encoding="utf-8")
            pictures.append(f)
    for tid in used:  # the prompts the runs were given, as files, for the prompt pages
        for lang, rel in (tasks.get(tid, {}).get("prompts") or {}).items():
            src = ROOT / rel
            if src.exists():
                dst = site / "prompts" / f"{tid}.{lang}.md"
                dst.parent.mkdir(parents=True, exist_ok=True)
                dst.write_text(src.read_text(encoding="utf-8", errors="replace"), encoding="utf-8")
    drawn = uml_picture.render(pictures)
    archi_index = {}  # per run: {prompt key: "" when Archi drew it, else why not}
    for out_file, png_dst, run_dir, key in archi_outputs:
        why = "no output file"
        if out_file.exists():
            got = archi_picture.views(out_file)
            if got:
                png_dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(next(iter(got.values())), png_dst)
                why = ""
            else:
                why = archi_picture.error(out_file) or "Archi is not installed here"
        archi_index.setdefault(run_dir, {})[key] = why
    for run_dir, idx in archi_index.items():
        f = site / "runs" / run_dir / "pic" / "archi.json"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps(idx, ensure_ascii=False))
    print(f"archi pictures: {sum(1 for i in archi_index.values() for v in i.values() if not v)} of "
          f"{sum(len(i) for i in archi_index.values())} outputs drawn by Archi")
    vendor = ROOT / "tools" / "vendor" / "bpmn-js"
    if vendor.exists():
        shutil.copytree(vendor, site / "vendor" / "bpmn-js", dirs_exist_ok=True)
    print(f"leaderboard pictures: {len(drawn)} of {len(pictures)} drawn"
          + ("" if uml_picture.available() else " (PlantUML is not installed)"))
    meta = {t: {k: tasks[t].get(k) for k in ("title", "language", "category", "source", "licence", "split", "references")}
            for t in used if t in tasks}
    counts = {}
    for t in tasks.values():
        c = counts.setdefault(t["source"], {"language": t["language"], "test": 0, "dev": 0, "licence": t["licence"]})
        c[t["split"]] += 1
    val = {}
    vf = ROOT / "docs" / "scoring-validation.json"
    if vf.exists():
        v = json.loads(vf.read_text())
        val = {"self": [v["self"]["perfect"], v["self"]["references"]],
               "rho": v["expert"]["spearman"]["match"]["spearman"], "n": v["expert"]["spearman"]["match"]["n"]}
    payload = json.dumps({"runs": data, "tasks": meta, "sources": counts, "validation": val, "metrics": METRICS, "pictures": bool(drawn), "archi": archi_picture.available(),
                          "repo": REPO}, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PAGE.replace("__DATA__", payload)
                   .replace("__UPDATED__", escape(time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()))))


PAGE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DiagramGPT Leaderboard</title>
<meta name="description" content="Leaderboard of local LLMs generating BPMN, ArchiMate and UML diagrams, scored against real reference diagrams.">
<style>
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#0e1013);--panel:light-dark(#f6f7f9,#16191e);--ink:light-dark(#14171c,#e8eaee);--muted:light-dark(#5b6370,#9aa3af);--line:light-dark(#e3e6ea,#262b33);--accent:light-dark(#2557d6,#7aa2ff);--ok:light-dark(#1a7f37,#4ac26b);--miss:light-dark(#c4222b,#ff6b6b);--extra:light-dark(#a35200,#f0a04b);--mid:light-dark(#8a6d00,#e3c35a)}
*{box-sizing:border-box;min-width:0}
[hidden]{display:none!important}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;overflow-x:clip}
::selection{background:color-mix(in srgb,var(--accent) 28%,transparent)}
a{color:var(--accent);text-underline-offset:3px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px;border-radius:4px}
header.top{border-bottom:1px solid var(--line);padding:14px max(4vw,16px);display:flex;align-items:center;gap:24px;flex-wrap:wrap}
.brand{font-weight:700;font-size:17px;letter-spacing:-.01em;color:var(--ink);text-decoration:none}
nav.tabs{display:flex;gap:4px}
nav.tabs a{padding:6px 12px;border-radius:8px;color:var(--muted);text-decoration:none;font-weight:500}
nav.tabs a.on{background:var(--panel);color:var(--ink)}
nav.tabs a:hover{color:var(--ink)}
main{padding:24px max(4vw,16px) 64px;max-width:1320px;margin:0 auto}
h1{font-size:28px;line-height:1.15;letter-spacing:-.02em;margin:0 0 6px}
h2{font-size:19px;letter-spacing:-.01em;margin:32px 0 10px}
h3{font-size:15px;margin:20px 0 8px}
p.lead{color:var(--muted);max-width:72ch;margin:0 0 18px}
.bar{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:14px 0}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:9px;padding:2px}
.seg button{border:0;background:none;color:var(--muted);font:inherit;font-weight:500;padding:5px 12px;border-radius:7px;cursor:pointer}
.seg button.on{background:var(--panel);color:var(--ink)}
select,input[type=search]{font:inherit;font-size:14px;color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:6px 10px}
.scroll{overflow-x:auto;border:1px solid var(--line);border-radius:12px}
table{border-collapse:collapse;width:100%;font-size:14px}
th,td{padding:8px 10px;text-align:left;border-bottom:1px solid var(--line);white-space:nowrap}
th{font-weight:600;font-size:12.5px;color:var(--muted);background:var(--panel)}
th.s{cursor:pointer;user-select:none}th.s:hover{color:var(--ink)}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
tbody tr:last-child td{border-bottom:0}
tr.go{cursor:pointer}tr.go:hover td{background:var(--panel)}
td.wrap{white-space:normal;min-width:220px}
.sub{color:var(--muted);font-size:12.5px}
.g{color:var(--ok)}.m{color:var(--mid)}.b{color:var(--miss)}
.meter{display:inline-block;vertical-align:middle;width:64px;height:6px;border-radius:3px;background:var(--line);margin-left:8px;overflow:hidden}
.meter i{display:block;height:100%;background:var(--accent)}
.empty{border:1px dashed var(--line);border-radius:12px;padding:28px;color:var(--muted);max-width:720px}
.crumb{font-size:13.5px;color:var(--muted);margin-bottom:10px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));gap:1px;background:var(--line);border:1px solid var(--line);border-radius:12px;overflow:hidden;margin:14px 0 22px}
.facts div{background:var(--bg);padding:10px 12px}.facts b{display:block;font-size:20px;font-variant-numeric:tabular-nums;letter-spacing:-.01em}.facts span{font-size:12.5px;color:var(--muted)}
.cmp{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}
.pic{display:flex;align-items:center;justify-content:center;height:clamp(260px,62vh,680px);padding:12px;background:#fff;border-radius:0 0 12px 12px;overflow:hidden}
.pic a{display:block;width:100%;height:100%}
.pic.bpmn{display:block;padding:0}
.pic>svg{display:block}
.prompt{white-space:pre-wrap;font:14px/1.55 ui-sans-serif,system-ui,sans-serif;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px;max-height:340px;overflow:auto;margin:0 0 18px}
.pic>a>img{display:block;width:100%;height:100%;object-fit:contain;cursor:zoom-in}
.pic .empty{color:#5b6370;background:none}
@media(max-width:860px){.cmp{grid-template-columns:minmax(0,1fr)}}
.pane{border:1px solid var(--line);border-radius:12px;overflow:hidden;background:var(--bg)}
.pane .hd{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:2px 12px;padding:9px 12px;border-bottom:1px solid var(--line);background:var(--panel);font-size:13.5px}
#mapwrap .pane svg{display:block;width:100%;height:420px;touch-action:none;cursor:grab}
#mapwrap .pane svg text{font:11.5px ui-sans-serif,system-ui,sans-serif;fill:var(--ink);paint-order:stroke;stroke:var(--bg);stroke-width:3px}
#mapwrap .pane svg text.t{fill:var(--muted);font-size:9.5px}
.nd>rect,.nd>circle,.nd>polygon{fill:var(--bg);stroke:var(--ink);stroke-width:1.2}
.nd.cont>rect{fill:none;stroke:var(--muted);stroke-width:1}
.nd.miss>rect,.nd.miss>circle,.nd.miss>polygon{stroke:var(--miss);stroke-width:2;stroke-dasharray:6 3;fill:color-mix(in srgb,var(--miss) 10%,var(--bg))}
.nd.extra>rect,.nd.extra>circle,.nd.extra>polygon{stroke:var(--extra);stroke-width:2;stroke-dasharray:2 3;fill:color-mix(in srgb,var(--extra) 10%,var(--bg))}
.nd.cont.miss>rect,.nd.cont.extra>rect{fill:none}
.nd.hl>rect,.nd.hl>circle,.nd.hl>polygon{stroke:var(--accent);stroke-width:3;stroke-dasharray:none}
.ed{stroke:var(--muted);stroke-width:1.2;fill:none}
.ed.miss{stroke:var(--miss);stroke-width:2;stroke-dasharray:6 3}
.ed.extra{stroke:var(--extra);stroke-width:2;stroke-dasharray:2 3}
.badge circle{stroke:none}.badge text{fill:#fff;stroke:none;font-weight:700;font-size:11px}
.legend{display:flex;gap:18px;flex-wrap:wrap;font-size:13px;color:var(--muted);margin:10px 2px 4px}
.legend svg{vertical-align:middle;margin-right:6px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
ul.items{margin:0;padding:0;list-style:none;font-size:13.5px}
ul.items li{padding:5px 0;border-bottom:1px solid var(--line)}
ul.items code,td code{font:12.5px ui-monospace,SFMono-Regular,Menlo,monospace;color:var(--muted);overflow-wrap:anywhere}
ul.items li{overflow-wrap:anywhere}
details{margin-top:8px}summary{cursor:pointer;color:var(--accent);font-size:13.5px}
.about{max-width:860px}.about p,.about li{max-width:72ch}
.note{font-size:13px;color:var(--muted)}
footer{border-top:1px solid var(--line);padding:16px max(4vw,16px);font-size:12.5px;color:var(--muted)}
@media(max-width:600px){h1{font-size:23px}th,td{padding:7px 8px}}
@media(prefers-reduced-motion:no-preference){#mapwrap .pane svg g.nd{transition:opacity .15s ease-out}}
</style></head><body>
<header class="top"><a class="brand" href="#/">DiagramGPT</a><nav class="tabs"><a href="#/" id="t-board">Leaderboard</a><a href="#/about" id="t-about">About the benchmark</a></nav></header>
<main id="app"></main>
<footer>Updated __UPDATED__ · scored automatically from each pushed <code>runs/&lt;run_id&gt;/</code> folder · <a href="https://github.com/ProsperousJoy/DiagramGPT">GitHub</a></footer>
<script>
{
const D=__DATA__, app=document.getElementById("app");
const NAME={match:"Match",element_f1:"Elements",relation_f1:"Relations",nesting_f1:"Nesting",layout_match:"Layout",syntax:"Syntax",valid:"Valid",cutoff:"Cutoff"};
const LANGS={bpmn:"BPMN",archimate:"ArchiMate",uml:"UML"},
KIND={"uml-class":"Class","uml-usecase":"Use case","uml-sequence":"Sequence","uml-activity":"Activity","uml-component":"Component","uml-deployment":"Deployment"},
langOf=t=>(LANGS[t.language]||t.language||"")+(KIND[t.category]?` (${KIND[t.category]})`:""),EXT={bpmn:".bpmn",archimate:".xml",uml:".uml"};
const esc=s=>String(s??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const f=v=>v==null?"–":(+v).toFixed(3);
const cls=(k,v)=>v==null?"":k==="cutoff"?(v<=.05?"g":v<=.2?"m":"b"):(v>=.8?"g":v>=.5?"m":"b");
const cell=(k,v,bar)=>`<td class="n ${cls(k,v)}">${f(v)}${bar&&v!=null?`<span class="meter"><i style="width:${Math.round(v*100)}%"></i></span>`:""}</td>`;
const cache={};
const getJSON=u=>cache[u]??=fetch(u).then(r=>{if(!r.ok)throw new Error(r.status);return r.json()});
let state={split:Object.keys(D.runs)[0]||"test",lang:"all"};
function tabs(on){document.getElementById("t-board").className=on==="board"?"on":"";document.getElementById("t-about").className=on==="about"?"on":""}
function seg(id,opts,cur){return `<span class="seg" id="${id}">${opts.map(([v,l])=>`<button data-v="${esc(v)}" class="${v===cur?"on":""}">${esc(l)}</button>`).join("")}</span>`}
function onSeg(id,fn){document.querySelectorAll(`#${id} button`).forEach(b=>b.onclick=()=>fn(b.dataset.v))}

function board(){
  tabs("board");
  const splits=Object.keys(D.runs);
  if(!splits.length){app.innerHTML=`<h1>Leaderboard</h1><p class="lead">Local models generating BPMN, ArchiMate and UML diagrams, each output compared with a real reference diagram.</p><div class="empty">No runs scored yet. Push a <code>runs/&lt;run_id&gt;/</code> folder to your branch; the control baselines are running and will appear here. <a href="#/about">How the benchmark works</a></div>`;return}
  if(!D.runs[state.split])state.split=splits[0];
  const runs=D.runs[state.split];
  const v=(r,m)=>state.lang==="all"?r.overall[m]:(r.lang[state.lang]||{})[m];
  const n=r=>state.lang==="all"?r.overall.n:(r.lang[state.lang]||{}).n;
  let h=`<h1>Leaderboard</h1><p class="lead">Local models (16 GB or less) generating BPMN, ArchiMate and UML diagrams. Every output is compared with a real reference diagram read from its original XML. Ranked by match, the mean of element and relation F1. <a href="#/about">How scoring works</a></p>
  <div class="bar">${seg("sp",splits.map(s=>[s,s==="test"?"Test split":"Dev split"]),state.split)}${seg("lg",[["all","All"],["bpmn","BPMN"],["archimate","ArchiMate"],["uml","UML"]],state.lang)}</div>`;
  const key=r=>(r.run.round||"")+"\u0000"+(r.run.profile||"?");
  const keys=[...new Set(runs.map(key))].sort((a,b)=>b.localeCompare(a));
  for(const k of keys){
    const [rnd,prof]=k.split("\u0000");
    const rs=runs.filter(r=>key(r)===k).sort((a,b)=>(v(b,"match")??-1)-(v(a,"match")??-1));
    h+=`<h2>${rnd?esc(rnd)+" · ":""}${esc(prof==="cpu"?"CPU profile":prof==="gpu"?"GPU profile":prof)} <span class="sub">${rnd?"same randomly drawn tasks for every run in this table · ":""}${prof==="cpu"?"16 GB RAM":prof==="gpu"?"RAM + VRAM ≤ 16 GB":""}</span></h2><div class="scroll"><table><thead><tr><th class="n">#</th><th>Run</th><th>Model</th><th>Approach</th><th class="n">Prompts</th>${D.metrics.map(m=>`<th class="n">${NAME[m]}</th>`).join("")}</tr></thead><tbody>`;
    rs.forEach((r,i)=>{h+=`<tr class="go" data-href="#/run/${encodeURIComponent(state.split)}/${encodeURIComponent(r.dir)}"><td class="n">${i+1}</td><td>${esc(r.run.run_id||r.dir)}<div class="sub">${esc(r.run.person||"")}${r.branch?" · "+esc(r.branch):""}</div></td><td>${esc(r.run.model)}</td><td>${esc(r.run.approach)}</td><td class="n">${n(r)??"–"}</td>${D.metrics.map(m=>cell(m,v(r,m),m==="match")).join("")}</tr>`});
    h+=`</tbody></table></div>`;
  }
  h+=`<p class="note">Runs are compared only within one table: the same benchmark round (the same randomly drawn tasks) and the same hardware profile. Cutoff: share of truncated outputs, lower is better. Click a run to see every prompt.</p>`;
  app.innerHTML=h;
  onSeg("sp",s=>{state.split=s;board()});onSeg("lg",l=>{state.lang=l;board()});
  app.querySelectorAll("tr.go").forEach(t=>t.onclick=()=>location.hash=t.dataset.href);
}

function runPage(split,dir){
  tabs("board");
  const r=(D.runs[split]||[]).find(x=>x.dir===dir);
  if(!r){app.innerHTML=`<div class="empty">Run not found. <a href="#/">Back to the leaderboard</a></div>`;return}
  const st={q:"",lang:"all",pl:"all",sort:"match",dir:1,limit:200};
  const render=()=>{
    let rows=r.rows.filter(x=>{const t=D.tasks[x[0]]||{};return (st.lang==="all"||t.language===st.lang)&&(st.pl==="all"||x[1]===st.pl)&&(!st.q||(x[0]+" "+(t.title||"")).toLowerCase().includes(st.q))});
    const mi=D.metrics.indexOf(st.sort);
    rows.sort((a,b)=>st.sort==="task"?a[0].localeCompare(b[0])*st.dir:(((a[3+mi]??-1)-(b[3+mi]??-1))*st.dir));
    const shown=rows.slice(0,st.limit);
    document.getElementById("rows").innerHTML=shown.map(x=>{const t=D.tasks[x[0]]||{};return `<tr class="go" data-k="${esc(x[0]+"|"+x[1])}"><td class="wrap">${esc(t.title||x[0])}<div class="sub">${esc(x[0])}</div></td><td>${esc(langOf(t))}</td><td>${esc(x[1])}</td>${D.metrics.map((m,j)=>cell(m,x[3+j],m==="match")).join("")}<td class="sub wrap">${esc(x[2])}</td></tr>`}).join("")||`<tr><td colspan="12" class="sub">No prompts match these filters.</td></tr>`;
    document.getElementById("more").innerHTML=rows.length>st.limit?`<button class="mbtn">Show ${Math.min(200,rows.length-st.limit)} more of ${rows.length-st.limit}</button>`:`<span class="note">${rows.length} prompts</span>`;
    const mb=document.querySelector(".mbtn");if(mb)mb.onclick=()=>{st.limit+=200;render()};
    document.querySelectorAll("#rows tr.go").forEach(t=>t.onclick=()=>location.hash=`#/run/${encodeURIComponent(split)}/${encodeURIComponent(dir)}/${encodeURIComponent(t.dataset.k)}`);
  };
  const o=r.overall,pls=[...new Set(r.rows.map(x=>x[1]))];
  app.innerHTML=`<div class="crumb"><a href="#/">Leaderboard</a> / ${esc(split)} split</div><h1>${esc(r.run.run_id||dir)}</h1>
  <p class="lead">${esc(r.run.model)} · ${esc(r.run.approach)} · ${esc(r.run.profile)} profile${r.scored_at?" · scored "+esc(r.scored_at):""}</p>
  <div class="facts">${["match","element_f1","relation_f1","layout_match","syntax","valid"].map(m=>`<div><b class="${cls(m,o[m])}">${f(o[m])}</b><span>${NAME[m]}</span></div>`).join("")}<div><b>${o.n??"–"}</b><span>Prompts</span></div><div><b class="${o.failed?"b":""}">${o.failed??"–"}</b><span>Failed</span></div></div>
  <div class="bar"><input type="search" id="q" placeholder="Search task" aria-label="Search task">${seg("lg2",[["all","All"],["bpmn","BPMN"],["archimate","ArchiMate"],["uml","UML"]],"all")}${pls.length>1?seg("pl",[["all","All prompts"],...pls.map(p=>[p,p])],"all"):""}</div>
  <div class="scroll"><table><thead><tr><th class="s" data-s="task">Task</th><th>Language</th><th>Prompt</th>${D.metrics.map(m=>`<th class="n s" data-s="${m}">${NAME[m]}</th>`).join("")}<th>Problem</th></tr></thead><tbody id="rows"></tbody></table></div><div class="bar" id="more"></div>`;
  document.getElementById("q").oninput=e=>{st.q=e.target.value.toLowerCase();st.limit=200;render()};
  onSeg("lg2",v=>{st.lang=v;st.limit=200;document.querySelectorAll("#lg2 button").forEach(b=>b.classList.toggle("on",b.dataset.v===v));render()});
  onSeg("pl",v=>{st.pl=v;st.limit=200;document.querySelectorAll("#pl button").forEach(b=>b.classList.toggle("on",b.dataset.v===v));render()});
  app.querySelectorAll("th.s").forEach(th=>th.onclick=()=>{st.dir=st.sort===th.dataset.s?-st.dir:1;st.sort=th.dataset.s;render()});
  render();
}

// ---------- drawing a diagram from its graph
const CONT=/^(participant|lane|subProcess|transaction|adHocSubProcess|Container|Grouping|Location|Region|StateMachine|Activity|Interaction|Package|Model|ActivityPartition|InteractionOperand|CombinedFragment|group)$/;
function layout(g){
  const ids=Object.keys(g.nodes), parent={};
  (g.nesting||[]).forEach(([p,c])=>{parent[c]=p});
  const parents=new Set(Object.values(parent));
  const box={};let positioned=ids.length&&ids.every(i=>g.nodes[i][2]);
  if(positioned){ids.forEach(i=>box[i]=g.nodes[i][2].slice());return {box,parents,parent,positioned}}
  const leaves=ids.filter(i=>!parents.has(i)), rank={};
  leaves.forEach(i=>rank[i]=0);
  for(let k=0;k<leaves.length;k++){let ch=false;for(const e of g.edges){const s=e[2],t=e[3];if(s in rank&&t in rank&&s!==t&&rank[t]<rank[s]+1&&rank[s]+1<leaves.length){rank[t]=rank[s]+1;ch=true}}if(!ch)break}
  const col={};
  leaves.forEach(i=>{const r=rank[i];col[r]=(col[r]||0)+1;box[i]=[40+r*190,40+(col[r]-1)*92,150,56]});
  const depth=i=>{let d=0,p=parent[i];while(p&&d<20){d++;p=parent[p]}return d};
  [...parents].sort((a,b)=>depth(b)-depth(a)).forEach(p=>{const kids=ids.filter(i=>parent[i]===p&&box[i]);if(!kids.length){box[p]=[40,40,150,56];return}
    const x0=Math.min(...kids.map(i=>box[i][0]))-18,y0=Math.min(...kids.map(i=>box[i][1]))-30,x1=Math.max(...kids.map(i=>box[i][0]+box[i][2]))+18,y1=Math.max(...kids.map(i=>box[i][1]+box[i][3]))+18;box[p]=[x0,y0,x1-x0,y1-y0]});
  ids.forEach(i=>{if(!box[i])box[i]=[40,40,150,56]});
  return {box,parents,parent,positioned};
}
function clip(b,x,y){const cx=b[0]+b[2]/2,cy=b[1]+b[3]/2,dx=x-cx,dy=y-cy;if(!dx&&!dy)return [cx,cy];const s=1/Math.max(Math.abs(dx)/(b[2]/2||1),Math.abs(dy)/(b[3]/2||1));return [cx+dx*Math.min(s,1),cy+dy*Math.min(s,1)]}
function shape(type,b){
  const base=type.split("|")[0],[x,y,w,h]=b,cx=x+w/2,cy=y+h/2;
  if(/Event$/.test(base)||base==="FinalState"||(base==="Pseudostate"&&/initial|final|terminate/.test(type))){const r=Math.max(6,Math.min(w,h)/2);return `<circle cx="${cx}" cy="${cy}" r="${r}"/>`}
  if(/Gateway$|^(DecisionNode|MergeNode)$|^Pseudostate\|kind=(choice|junction)/.test(type))return `<polygon points="${cx},${y} ${x+w},${cy} ${cx},${y+h} ${x},${cy}"/>`;
  return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${CONT.test(base)?4:8}"/>`;
}
function fit(label,w){const n=Math.max(4,Math.floor(w/6.4));return label.length>n?label.slice(0,n-1)+"…":label}
function drawSVG(g,role,paired,pairedEdges){
  const L=layout(g),{box,parents}=L,ids=Object.keys(g.nodes);
  const all=Object.values(box);if(!all.length)return {svg:`<svg viewBox="0 0 400 200"><text x="20" y="40">No elements</text></svg>`};
  const x0=Math.min(...all.map(b=>b[0]))-30,y0=Math.min(...all.map(b=>b[1]))-30,x1=Math.max(...all.map(b=>b[0]+b[2]))+30,y1=Math.max(...all.map(b=>b[1]+b[3]))+30;
  const order=ids.slice().sort((a,b)=>(parents.has(b)?1:0)-(parents.has(a)?1:0)||box[b][2]*box[b][3]-box[a][2]*box[a][3]);
  const bad=role==="ref"?"miss":"extra";
  let s=`<svg viewBox="${x0} ${y0} ${x1-x0} ${y1-y0}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="${role==="ref"?"Answer key":"Model output"} diagram"><defs><marker id="a-${role}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="context-stroke"/></marker></defs><g class="vp">`;
  for(const i of order){const [type,label]=g.nodes[i],b=box[i],cont=parents.has(i)||CONT.test(type.split("|")[0]);const st=paired.has(i)?"":bad;
    const base=type.split("|")[0],big=b[2]>=60&&b[3]>=34&&!cont;
    s+=`<g class="nd ${cont?"cont":""} ${st}" data-id="${esc(i)}"><title>${esc(type)}${label?": "+esc(label):""}${st?(st==="miss"?" (missed by the output)":" (not in the answer key)"):""}</title>${shape(type,b)}`;
    if(cont)s+=`<text x="${b[0]+6}" y="${b[1]+14}">${esc(fit(label||base,b[2]-12))}</text>`;
    else if(big){s+=`<text x="${b[0]+b[2]/2}" y="${b[1]+b[3]/2+(label?0:4)}" text-anchor="middle">${esc(fit(label,b[2]-10))}</text><text class="t" x="${b[0]+b[2]/2}" y="${b[1]+b[3]/2+13}" text-anchor="middle">${esc(fit(base,b[2]-10))}</text>`}
    else if(label)s+=`<text x="${b[0]+b[2]/2}" y="${b[1]+b[3]+12}" text-anchor="middle">${esc(fit(label,120))}</text>`;
    if(st){const bx=b[0]+b[2]-2,by=b[1]+2;s+=`<g class="badge"><circle cx="${bx}" cy="${by}" r="7" fill="var(--${st})"/><text x="${bx}" y="${by+4}" text-anchor="middle">${st==="miss"?"×":"+"}</text></g>`}
    s+=`</g>`}
  for(const e of g.edges){const sb=box[e[2]],tb=box[e[3]];if(!sb||!tb)continue;
    const [sx,sy]=clip(sb,tb[0]+tb[2]/2,tb[1]+tb[3]/2),[tx,ty]=clip(tb,sb[0]+sb[2]/2,sb[1]+sb[3]/2);
    const st=pairedEdges.has(e[0])?"":bad,und=/^(association|Association|Connector|Line|CommunicationPath)\b/.test(e[1])&&!/isDirected=true/.test(e[1]);
    s+=`<line class="ed ${st}" x1="${sx}" y1="${sy}" x2="${tx}" y2="${ty}"${und?"":` marker-end="url(#a-${role})"`}><title>${esc(e[1])}${e[4]?": "+esc(e[4]):""}${st?(st==="miss"?" (missed by the output)":" (not in the answer key)"):""}</title></line>`;
    if(e[4])s+=`<text class="t" x="${(sx+tx)/2}" y="${(sy+ty)/2-3}" text-anchor="middle">${esc(fit(e[4],90))}</text>`}
  s+=`</g></svg>`;
  return {svg:s,positioned:L.positioned};
}
function panZoom(svg){
  const vb=svg.viewBox.baseVal,orig=[vb.x,vb.y,vb.width,vb.height];let drag=null;
  svg.addEventListener("wheel",e=>{e.preventDefault();const k=e.deltaY>0?1.12:1/1.12,r=svg.getBoundingClientRect(),px=vb.x+(e.clientX-r.left)/r.width*vb.width,py=vb.y+(e.clientY-r.top)/r.height*vb.height;vb.x=px-(px-vb.x)*k;vb.y=py-(py-vb.y)*k;vb.width*=k;vb.height*=k},{passive:false});
  svg.addEventListener("pointerdown",e=>{drag=[e.clientX,e.clientY,vb.x,vb.y];svg.setPointerCapture(e.pointerId)});
  svg.addEventListener("pointermove",e=>{if(!drag)return;const r=svg.getBoundingClientRect();vb.x=drag[2]-(e.clientX-drag[0])/r.width*vb.width;vb.y=drag[3]-(e.clientY-drag[1])/r.height*vb.height});
  svg.addEventListener("pointerup",()=>drag=null);
  svg.addEventListener("dblclick",()=>{[vb.x,vb.y,vb.width,vb.height]=orig});
}

async function promptPage(split,dir,key){
  tabs("board");
  const [tid,lang]=key.split("|"),t=D.tasks[tid]||{},r=(D.runs[split]||[]).find(x=>x.dir===dir),row=r&&r.rows.find(x=>x[0]===tid&&x[1]===lang);
  app.innerHTML=`<div class="crumb"><a href="#/">Leaderboard</a> / <a href="#/run/${encodeURIComponent(split)}/${encodeURIComponent(dir)}">${esc(dir)}</a></div><h1>${esc(t.title||tid)}</h1><p class="lead">${esc(langOf(t))} · prompt ${esc(lang)} · ${esc(t.source||"")} · loading…</p>`;
  let det,ref;
  try{det=(await getJSON(`runs/${encodeURIComponent(dir)}/details.${split}.json`))[key]}catch(e){det=null}
  if(!det){app.querySelector(".lead").textContent="No details recorded for this prompt.";return}
  try{ref=det.rk?await getJSON(`refs/${det.rk}.json`):null}catch(e){ref=null}
  const nm=det.nm||{},em=det.em||{},out=det.og,R=det.r||{},S=det.s||{};
  const refFile=det.ref&&(det.ref.file||det.ref.notation||det.ref.plantuml);
  let h=`<div class="crumb"><a href="#/">Leaderboard</a> / <a href="#/run/${encodeURIComponent(split)}/${encodeURIComponent(dir)}">${esc(dir)}</a> / ${esc(tid)}</div><h1>${esc(t.title||tid)}</h1>
  <p class="lead">${esc(langOf(t))} · prompt <b>${esc(lang)}</b> · source ${esc(t.source||"")} (${esc(t.licence||"")})${refFile?` · <a href="${esc(D.repo+refFile)}">answer key file</a>`:""} · <a href="runs/${encodeURIComponent(dir)}/out/${encodeURIComponent(tid+"."+lang+(EXT[t.language]||".xml"))}">output file</a></p>`;
  if(row)h+=`<div class="facts">${D.metrics.map((m,j)=>`<div><b class="${cls(m,row[3+j])}">${f(row[3+j])}</b><span>${NAME[m]}</span></div>`).join("")}</div>`;
  h+=`<h2>Prompt (input)</h2><pre class="prompt" id="prompt">loading…</pre><h2>Output compared with the answer key</h2>`;
  if(det.pe)h+=`<div class="empty b">The output does not parse as XML: ${esc(det.pe)}</div>`;
  const umlPics=D.pictures&&det.ref&&det.ref.plantuml, bpmnPics=t.language==="bpmn"&&det.rk, archiPics=t.language==="archimate"&&det.rk;
  const pics=umlPics||bpmnPics||archiPics, picBase=`runs/${encodeURIComponent(dir)}/pic/${encodeURIComponent(tid+"."+lang)}`;
  const noOut=`<div class="empty">${det.pe?"Nothing to draw: the output does not parse.":"Nothing to draw: no compared elements in the output."}</div>`;
  if(pics)h+=`<div class="bar"><div class="seg" id="view"><button data-v="pic" class="on">Notation pictures</button><button data-v="map">Element map (paired / missed / added)</button></div></div>`;
  if(umlPics)h+=`<div class="cmp" id="picwrap"><div class="pane"><div class="hd"><b>Answer key</b><span class="sub">the original file, drawn by PlantUML · <a href="refs/${esc(det.rk)}.puml">text</a></span></div><div class="pic">${picImg(`refs/${det.rk}.png`)}</div></div>
  <div class="pane"><div class="hd"><b>Model output</b><span class="sub">the output's UML model written as PlantUML by our converter${t.category==="uml-activity"?" (activity: Graphviz)":""} · <a href="${picBase}.puml">text</a></span></div><div class="pic">${out&&Object.keys(out.nodes||{}).length?picImg(`${picBase}.png`):noOut}</div></div></div>`;
  if(bpmnPics)h+=`<div class="cmp" id="picwrap"><div class="pane"><div class="hd"><b>Answer key</b><span class="sub">drawn by bpmn-js from the file's own diagram coordinates</span></div><div class="pic bpmn" id="kbpmn"><div class="empty">loading…</div></div></div>
  <div class="pane"><div class="hd"><b>Model output</b><span class="sub">drawn by bpmn-js from the file's own diagram coordinates</span></div><div class="pic bpmn" id="obpmn"><div class="empty">loading…</div></div></div></div>`;
  if(archiPics)h+=`<div class="cmp" id="picwrap"><div class="pane"><div class="hd"><b>Answer key</b><span class="sub" id="kcap">drawn by Archi from the file</span></div><div class="pic" id="karchi">${picImg(`refs/${det.rk}.png`,"karchi")}</div></div>
  <div class="pane"><div class="hd"><b>Model output</b><span class="sub" id="ocap">drawn by Archi from the file</span></div><div class="pic" id="oarchi">${det.pe?noOut:picImg(`${picBase}.png`,"oarchi")}</div></div></div>`;
  h+=`<div id="mapwrap"${pics?" hidden":""}><div class="legend"><span><svg width="26" height="14"><rect x="1" y="1" width="24" height="12" rx="3" fill="none" stroke="currentColor"/></svg>Paired</span><span><svg width="26" height="14"><rect x="1" y="1" width="24" height="12" rx="3" fill="none" stroke="var(--miss)" stroke-width="2" stroke-dasharray="6 3"/></svg>Missed (in the key, not in the output) ×</span><span><svg width="26" height="14"><rect x="1" y="1" width="24" height="12" rx="3" fill="none" stroke="var(--extra)" stroke-width="2" stroke-dasharray="2 3"/></svg>Added (in the output, not in the key) +</span><span>Hover an element to find its pair · scroll to zoom · drag to pan · double-click resets</span></div>
  <div class="cmp"><div class="pane"><div class="hd"><b>Answer key</b><span class="sub" id="kinfo"></span></div><div id="kpane"></div></div><div class="pane"><div class="hd"><b>Model output</b><span class="sub" id="oinfo"></span></div><div id="opane"></div></div></div>
  </div><div class="cols"><div><h3>Missed elements (${(R.missed_elements||[]).length})</h3>${items(R.missed_elements,x=>`<code>${esc(x[0])}</code> ${esc(x[1])}`)}</div>
  <div><h3>Added elements (${(R.extra_elements||[]).length})</h3>${items(R.extra_elements,x=>`<code>${esc(x[0])}</code> ${esc(x[1])}`)}</div>
  <div><h3>Missed relations (${(R.missed_relations||[]).length})</h3>${items(R.missed_relations,x=>`<code>${esc(x[0])}</code> ${esc(x[1])} → ${esc(x[2])}`)}</div>
  <div><h3>Added relations (${(R.extra_relations||[]).length})</h3>${items(R.extra_relations,x=>`<code>${esc(x[0])}</code> ${esc(x[1])} → ${esc(x[2])}`)}</div></div>
  <h2>Syntactic accuracy</h2><p class="note">Schema part ${f(S.schema)} (official XSD) · rules part ${f(S.rules)} (rules quoted from the specification)</p>`;
  if((S.errors||[]).length)h+=`<details><summary>${S.errors.length} schema errors</summary><ul class="items">${S.errors.map(e=>`<li><code>${esc(e)}</code></li>`).join("")}</ul></details>`;
  const rs=Object.entries(S.summary||{});
  if(rs.length)h+=`<div class="scroll" style="margin-top:10px"><table><thead><tr><th>Rule</th><th class="n">Passed</th><th class="n">Failed</th><th>Source</th></tr></thead><tbody>${rs.map(([n,v])=>`<tr><td><code>${esc(n)}</code></td><td class="n">${v.passed}</td><td class="n ${v.failed?"b":""}">${v.failed}</td><td class="wrap sub">${esc(v.source)}</td></tr>`).join("")}</tbody></table></div>`;
  if((S.failed||[]).length)h+=`<details><summary>${S.failed.length} failed checks</summary><ul class="items">${S.failed.map(x=>`<li><code>${esc(x.rule)}</code> on <code>${esc(x.element)}</code> ${esc(x.detail)}</li>`).join("")}</ul></details>`;
  h+=`<details><summary>All ${(R.paired||[]).length} paired elements</summary>${items(R.paired,x=>`<code>${esc(x[0])}</code> ${esc(x[1])} → ${esc(x[2])}`)}</details>`;
  app.innerHTML=h;
  const kp=document.getElementById("kpane"),op=document.getElementById("opane");
  fetch(`prompts/${encodeURIComponent(tid+"."+lang)}.md`).then(r=>r.ok?r.text():Promise.reject()).then(x=>{document.getElementById("prompt").textContent=x}).catch(()=>{document.getElementById("prompt").textContent="Prompt not available."});
  if(bpmnPics){bpmnDraw("kbpmn",`refs/${det.rk}.bpmn`);if(det.pe)document.getElementById("obpmn").innerHTML=noOut;else bpmnDraw("obpmn",`runs/${encodeURIComponent(dir)}/out/${encodeURIComponent(tid+"."+lang+(EXT[t.language]||".xml"))}`)}
  if(archiPics){
    const why=await getJSON(`runs/${encodeURIComponent(dir)}/pic/archi.json`).then(x=>x[key]).catch(()=>undefined);
    const fall=(id,cap,g,msg)=>{const el=document.getElementById(id);if(!el||!g||!Object.keys(g.nodes||{}).length)return;el.innerHTML=archiVP(g);el.style.background="#fff";document.getElementById(cap).textContent=msg};
    window.__archiFail=id=>{if(id==="karchi")fall("karchi","kcap",ref,"Archi could not draw this view; drawn by our renderer in Visual Paradigm's ArchiMate notation from the file's own coordinates");
      else fall("oarchi","ocap",out,`Archi could not open this file${why?" ("+why+")":""}; drawn by our renderer in Visual Paradigm's ArchiMate notation from the file's own coordinates`)};
    if(why&&!det.pe)window.__archiFail("oarchi");
  }
  const vw=document.getElementById("view");
  if(vw)vw.onclick=e=>{const b=e.target.closest("button");if(!b)return;vw.querySelectorAll("button").forEach(x=>x.classList.toggle("on",x===b));document.getElementById("picwrap").hidden=b.dataset.v!=="pic";const m=document.getElementById("mapwrap");m.hidden=b.dataset.v!=="map";if(!m.hidden)window.dispatchEvent(new Event("resize"))};
  const outPaired=new Set(Object.values(nm)),outEdges=new Set(Object.values(em));
  if(ref&&!ref.error){const d=drawSVG(ref,"ref",new Set(Object.keys(nm)),new Set(Object.keys(em)));kp.innerHTML=d.svg;document.getElementById("kinfo").textContent=`${Object.keys(ref.nodes).length} elements · ${ref.edges.length} relations${d.positioned?"":" · laid out by rank (no positions in the file)"}`}else kp.innerHTML=`<div class="empty">Answer key not available.</div>`;
  if(out){const d=drawSVG(out,"out",outPaired,outEdges);op.innerHTML=d.svg;document.getElementById("oinfo").textContent=`${Object.keys(out.nodes).length} elements · ${out.edges.length} relations${d.positioned?"":" · laid out by rank (no positions in the file)"}`}else op.innerHTML=`<div class="empty">${det.pe?"Nothing to draw: the output does not parse.":"No output graph recorded."}</div>`;
  const panes=[...document.querySelectorAll("#mapwrap .pane svg")];
  const size=()=>{const ar=Math.max(...panes.map(s=>s.viewBox.baseVal.height/s.viewBox.baseVal.width));panes.forEach(s=>{s.style.height=Math.round(Math.min(680,Math.max(240,s.clientWidth*ar)))+"px"})};
  size();const ro=new ResizeObserver(size);panes.forEach(s=>ro.observe(s.parentElement));
  panes.forEach(panZoom);
  const back={};Object.entries(nm).forEach(([k,v])=>back[v]=k);
  const hl=(pane,id,on)=>{if(!id)return;const el=[...document.querySelectorAll(`#${pane} g.nd`)].find(n=>n.dataset.id===id);if(el)el.classList.toggle("hl",on)};
  kp.querySelectorAll("g.nd").forEach(n=>{n.onpointerenter=()=>{n.classList.add("hl");hl("opane",nm[n.dataset.id],true)};n.onpointerleave=()=>{n.classList.remove("hl");hl("opane",nm[n.dataset.id],false)}});
  op.querySelectorAll("g.nd").forEach(n=>{n.onpointerenter=()=>{n.classList.add("hl");hl("kpane",back[n.dataset.id],true)};n.onpointerleave=()=>{n.classList.remove("hl");hl("kpane",back[n.dataset.id],false)}});
}
function picImg(src,fallbackId){const onerr=fallbackId?`window.__archiFail&&window.__archiFail('${fallbackId}')`:`this.closest('.pic').innerHTML='<div class=empty>Picture not available.</div>'`;return `<a href="${src}" target="_blank" rel="noopener"><img src="${src}" alt="diagram picture" loading="lazy" onerror="${onerr}"></a>`}
let bpmnLib=null;
function bpmnLoad(){if(bpmnLib)return bpmnLib;bpmnLib=new Promise((ok,no)=>{for(const c of ["vendor/bpmn-js/assets/diagram-js.css","vendor/bpmn-js/assets/bpmn-js.css","vendor/bpmn-js/assets/bpmn-font/css/bpmn-embedded.css"]){const l=document.createElement("link");l.rel="stylesheet";l.href=c;document.head.appendChild(l)}const s=document.createElement("script");s.src="vendor/bpmn-js/bpmn-navigated-viewer.production.min.js";s.onload=()=>ok(window.BpmnJS);s.onerror=no;document.head.appendChild(s)});return bpmnLib}
async function bpmnDraw(id,url){const el=document.getElementById(id);try{const [B,xml]=await Promise.all([bpmnLoad(),fetch(url).then(r=>{if(!r.ok)throw new Error("file not found");return r.text()})]);el.innerHTML="";const v=new B({container:el});await v.importXML(xml);v.get("canvas").zoom("fit-viewport","auto")}catch(e){el.innerHTML=`<div class="empty">bpmn-js could not draw this file: ${esc(String(e.message||e)).slice(0,300)}</div>`}}
const VP_FILL={business:"#feff99",application:"#f0ffff",technology:"#cdffcc",motivation:"#adb0ff",strategy:"#f5deaa",implementation:"#fdd4fd",migration:"#e0ffe0",other:"#ffffff"};
function vpLayer(t){if(/^Business|^Contract$|^Representation$|^Product$/.test(t))return"business";if(/^Application|^DataObject$/.test(t))return"application";if(/^Technology|^Node$|^Device$|^SystemSoftware$|^Path$|^CommunicationNetwork$|^Artifact$|^Equipment$|^Facility$|^DistributionNetwork$|^Material$/.test(t))return"technology";if(/^(Stakeholder|Driver|Assessment|Goal|Outcome|Principle|Requirement|Constraint|Meaning|Value)$/.test(t))return"motivation";if(/^(Resource|Capability|ValueStream|CourseOfAction)$/.test(t))return"strategy";if(/^(WorkPackage|Deliverable|ImplementationEvent)$/.test(t))return"implementation";if(/^(Plateau|Gap)$/.test(t))return"migration";return"other"}
function vpIcon(t,x,y){const s=`stroke="#000" stroke-width="1" fill="none"`;
  if(/Actor$|^Stakeholder$/.test(t))return `<g ${s}><circle cx="${x+5}" cy="${y+3}" r="2.5"/><path d="M${x+5} ${y+5.5}v5M${x+1} ${y+7.5}h8M${x+5} ${y+10.5}l-3.5 4M${x+5} ${y+10.5}l3.5 4"/></g>`;
  if(/Role$/.test(t))return `<g ${s}><path d="M${x+3} ${y+2}h7a3 4 0 0 1 0 8h-7a3 4 0 0 1 0-8z"/><ellipse cx="${x+3}" cy="${y+6}" rx="2.5" ry="4"/></g>`;
  if(/Collaboration$/.test(t))return `<g ${s}><circle cx="${x+4}" cy="${y+6}" r="4"/><circle cx="${x+8}" cy="${y+6}" r="4"/></g>`;
  if(/Component$/.test(t))return `<g ${s}><rect x="${x+3}" y="${y}" width="9" height="12"/><rect x="${x}" y="${y+2}" width="6" height="3" fill="#fff"/><rect x="${x}" y="${y+7}" width="6" height="3" fill="#fff"/></g>`;
  if(/Interface$/.test(t))return `<g ${s}><circle cx="${x+9}" cy="${y+6}" r="3.5"/><path d="M${x} ${y+6}h5.5"/></g>`;
  if(/Process$/.test(t))return `<g ${s}><path d="M${x} ${y+4}h8v-3l5 5-5 5v-3h-8z"/></g>`;
  if(/Function$/.test(t))return `<g ${s}><path d="M${x+1} ${y+13}v-9l5-4 5 4v9l-5-4z"/></g>`;
  if(/Interaction$/.test(t))return `<g ${s}><path d="M${x+5} ${y}a6 6 0 0 0 0 12zM${x+8} ${y}a6 6 0 0 1 0 12z"/></g>`;
  if(/Event$/.test(t))return `<g ${s}><path d="M${x} ${y+1}h9a4 5 0 0 1 0 10h-9l4-5z"/></g>`;
  if(/Service$/.test(t))return `<g ${s}><rect x="${x}" y="${y+2}" width="13" height="8" rx="4"/></g>`;
  if(/Object$|^Contract$|^Deliverable$/.test(t))return `<g ${s}><rect x="${x}" y="${y+1}" width="13" height="10"/><path d="M${x} ${y+4}h13"/></g>`;
  if(/^Node$|^Device$|^Facility$|^Equipment$/.test(t))return `<g ${s}><path d="M${x} ${y+4}h9v8h-9zM${x} ${y+4}l3-3h9l-3 3M${x+12} ${y+1}v8l-3 3"/></g>`;
  if(/^SystemSoftware$/.test(t))return `<g ${s}><circle cx="${x+7}" cy="${y+5}" r="4.5"/><circle cx="${x+5}" cy="${y+7}" r="4.5"/></g>`;
  if(/^Artifact$/.test(t))return `<g ${s}><path d="M${x+1} ${y}h7l3 3v10h-10zM${x+8} ${y}v3h3"/></g>`;
  if(/^Goal$|^Outcome$/.test(t))return `<g ${s}><circle cx="${x+6}" cy="${y+6}" r="5.5"/><circle cx="${x+6}" cy="${y+6}" r="3"/><circle cx="${x+6}" cy="${y+6}" r=".8" fill="#000"/></g>`;
  if(/^Requirement$|^Constraint$/.test(t))return `<g ${s}><path d="M${x+3} ${y+2}h10l-3 8h-10z"/>${t==="Constraint"?`<path d="M${x+5} ${y+2}l-3 8"/>`:""}</g>`;
  if(/^Principle$/.test(t))return `<g ${s}><rect x="${x+1}" y="${y}" width="10" height="12"/><path d="M${x+6} ${y+2}v5M${x+6} ${y+9}v1"/></g>`;
  if(/^Driver$/.test(t))return `<g ${s}><circle cx="${x+6}" cy="${y+6}" r="4.5"/><path d="M${x+6} ${y}v12M${x} ${y+6}h12"/></g>`;
  if(/^Capability$/.test(t))return `<g ${s}><path d="M${x} ${y+12}h12v-4h-4v-4h-4v-4h-4z"/></g>`;
  if(/^WorkPackage$/.test(t))return `<g ${s}><path d="M${x+11} ${y+6}a5 5 0 1 1-2-4l2-1"/></g>`;
  return ""}
function archiVP(g){const N=g.nodes||{},ids=Object.keys(N).filter(i=>N[i][2]);if(!ids.length)return `<div class="empty">No positions in the file to draw.</div>`;
  let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;ids.forEach(i=>{const [x,y,w,h]=N[i][2];x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x+w);y1=Math.max(y1,y+h)});
  const P=20,W=x1-x0+2*P,H=y1-y0+2*P,X=v=>v-x0+P,Y=v=>v-y0+P;
  const order=ids.slice().sort((a,b)=>N[b][2][2]*N[b][2][3]-N[a][2][2]*N[a][2][3]);
  let o=`<svg viewBox="0 0 ${W} ${H}" width="100%" height="100%" preserveAspectRatio="xMidYMid meet" font-family="Helvetica,Arial,sans-serif" font-size="11"><defs>
  <marker id="vfa" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z"/></marker>
  <marker id="voa" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0L10 5L0 10" fill="none" stroke="#000"/></marker>
  <marker id="vht" viewBox="0 0 12 12" refX="12" refY="6" markerWidth="10" markerHeight="10" orient="auto-start-reverse"><path d="M0 0L12 6L0 12z" fill="#fff" stroke="#000"/></marker>
  <marker id="vfd" viewBox="0 0 16 10" refX="0" refY="5" markerWidth="12" markerHeight="8" orient="auto-start-reverse"><path d="M0 5L8 0L16 5L8 10z"/></marker>
  <marker id="vhd" viewBox="0 0 16 10" refX="0" refY="5" markerWidth="12" markerHeight="8" orient="auto-start-reverse"><path d="M0 5L8 0L16 5L8 10z" fill="#fff" stroke="#000"/></marker>
  <marker id="vdot" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6"><circle cx="5" cy="5" r="4"/></marker></defs><rect width="${W}" height="${H}" fill="#fff"/>`;
  const box={};
  order.forEach(i=>{const [t0,lab,b]=N[i],t=t0.split("|")[0],[x,y,w,h]=b;box[i]=[X(x),Y(y),w,h];const fill=VP_FILL[vpLayer(t)];
    if(t==="Junction"){o+=`<circle cx="${X(x)+w/2}" cy="${Y(y)+h/2}" r="${Math.min(w,h)/2}" fill="${/or/i.test(t0)?"#fff":"#000"}" stroke="#000"/>`;return}
    if(t==="Grouping"){o+=`<rect x="${X(x)}" y="${Y(y)}" width="${w}" height="${h}" fill="none" stroke="#000" stroke-dasharray="6 3"/><text x="${X(x)+6}" y="${Y(y)+14}" font-weight="bold">${esc(lab)}</text>`;return}
    const rx=/Service$/.test(t)?Math.min(h/2,w/2):/(Process|Function|Interaction|Event)$|^ValueStream$|^CourseOfAction$|^WorkPackage$/.test(t)?10:0;
    if(/^(Node|Device|Facility|Equipment)$/.test(t)&&w>30&&h>30){const d=8;o+=`<path d="M${X(x)} ${Y(y)+d}h${w-d}v${h-d}h-${w-d}z" fill="${fill}" stroke="#000"/><path d="M${X(x)} ${Y(y)+d}l${d}-${d}h${w-d}v${h-d}l-${d} ${d}M${X(x)+w-d} ${Y(y)+d}l${d}-${d}" fill="${fill}" stroke="#000"/>`}
    else o+=`<rect x="${X(x)}" y="${Y(y)}" width="${w}" height="${h}" rx="${rx}" fill="${fill}" stroke="#000"/>`;
    o+=vpIcon(t,X(x)+w-17,Y(y)+4);
    const inner=ids.some(j=>j!==i&&N[j][2][0]>=x&&N[j][2][1]>=y&&N[j][2][0]+N[j][2][2]<=x+w&&N[j][2][1]+N[j][2][3]<=y+h);
    const lines=wrap(lab||"",Math.max(6,Math.floor((w-14)/6.2))).slice(0,4);
    lines.forEach((l,k)=>{o+=`<text x="${X(x)+w/2}" y="${inner?Y(y)+15+k*13:Y(y)+h/2-(lines.length-1)*6.5+4+k*13}" text-anchor="middle">${esc(l)}</text>`})});
  const STY={Composition:["","vfd",""],Aggregation:["","vhd",""],Assignment:["","vdot","vfa"],Realization:["2 3","","vht"],Serving:["","","voa"],Access:["2 3","","voa"],Influence:["6 3","","voa"],Triggering:["","","vfa"],Flow:["6 3","","vfa"],Specialization:["","","vht"],Association:["","",""]};
  (g.edges||[]).forEach(e=>{const a=box[e[2]],b=box[e[3]];if(!a||!b)return;const t=e[1].split("|")[0],st=STY[t]||["","",""];
    const c1=[a[0]+a[2]/2,a[1]+a[3]/2],c2=[b[0]+b[2]/2,b[1]+b[3]/2],p1=clipBox(c1,c2,a),p2=clipBox(c2,c1,b);
    const end=t==="Association"&&/isDirected=true/.test(e[1])?"voa":st[2];
    o+=`<path d="M${p1[0]} ${p1[1]}L${p2[0]} ${p2[1]}" stroke="#000" fill="none"${st[0]?` stroke-dasharray="${st[0]}"`:""}${st[1]?` marker-start="url(#${st[1]})"`:""}${end?` marker-end="url(#${end})"`:""}/>`;
    if(e[4])o+=`<text x="${(p1[0]+p2[0])/2}" y="${(p1[1]+p2[1])/2-3}" text-anchor="middle" font-size="10">${esc(e[4])}</text>`});
  return o+`</svg>`}
function clipBox(c,o,b){const [x,y,w,h]=b,dx=o[0]-c[0],dy=o[1]-c[1];if(!dx&&!dy)return c;const s=Math.min(dx?Math.abs(w/2/dx):1e9,dy?Math.abs(h/2/dy):1e9);return [c[0]+dx*Math.min(s,1),c[1]+dy*Math.min(s,1)]}
function wrap(s,n){const out=[];let cur="";for(const w of s.split(/\s+/)){if((cur+" "+w).trim().length>n&&cur){out.push(cur);cur=w}else cur=(cur+" "+w).trim()}if(cur)out.push(cur);return out}
function items(xs,fmt){xs=xs||[];return xs.length?`<ul class="items">${xs.slice(0,200).map(x=>`<li>${fmt(x)}</li>`).join("")}</ul>`:`<p class="note">None.</p>`}

function about(){
  tabs("about");
  const S=D.sources,V=D.validation;
  const rows=Object.entries(S).sort((a,b)=>a[1].language.localeCompare(b[1].language)||(b[1].test+b[1].dev)-(a[1].test+a[1].dev));
  app.innerHTML=`<div class="about"><h1>About the benchmark</h1>
  <p class="lead">DiagramGPT measures how well local language models (16 GB or less) draw BPMN, ArchiMate and UML diagrams. Each output is compared with a real diagram made by people or organisations, read straight from its original XML file. Nothing in the answer keys was written by the team.</p>
  <h2>What a model must produce</h2>
  <p>The same kind of file as the answer key: BPMN 2.0 XML with its diagram layout, an ArchiMate exchange file with one view, or a UML model in XMI. Every prompt is a text people wrote about the process or system (an exercise, a process description, a model's own documentation, a README section), unchanged, after one fixed line that names the diagram kind. A task is in the test set only if its text names at least 70% of the answer key's labelled elements (strict word match). Indonesian prompts are translations of the English text by Claude and are marked as such. Each benchmark round draws 3 test tasks per category at random; runs are compared within a round.</p>
  <h2>How a score is made</h2>
  <div class="scroll"><table><thead><tr><th>Metric</th><th>What it measures</th></tr></thead><tbody>
  <tr><td>Match</td><td class="wrap">The headline: mean of element F1 and relation F1. Ranks the leaderboard.</td></tr>
  <tr><td>Elements</td><td class="wrap">Elements paired with the answer key's: same type (the standard's own name) and a similar label (fuzzy match or multilingual embedding, threshold 0.7).</td></tr>
  <tr><td>Relations</td><td class="wrap">Relationships of the same type whose two ends are paired elements.</td></tr>
  <tr><td>Nesting</td><td class="wrap">Containment reproduced: lanes and pools, sub-processes, nested ArchiMate boxes, UML ownership.</td></tr>
  <tr><td>Layout</td><td class="wrap">Share of the answer key's left/right and above/below relations the output reproduces.</td></tr>
  <tr><td>Syntax</td><td class="wrap">The official XSD (OMG BPMN 2.0.2, Open Group exchange format) plus rules quoted from the specifications: the BPMN spec with page numbers, the ArchiMate 3.2 relationship table, the OCL constraints of the OMG's UML.xmi.</td></tr>
  <tr><td>Valid</td><td class="wrap">The file passes the official schema.</td></tr>
  <tr><td>Cutoff</td><td class="wrap">The output was truncated. Lower is better.</td></tr></tbody></table></div>
  ${V.self?`<h2>Is the scorer trustworthy?</h2><p>Every answer key compared with itself scores 1.0 (${V.self[0]} of ${V.self[1]}). On ${V.n} BPMN diagrams graded 0 to 5 by a human expert, the match score rises with the grade (Spearman ${(+V.rho).toFixed(2)}). Details in <a href="${esc(D.repo)}docs/scoring-validation.md">docs/scoring-validation.md</a>.</p>`:""}
  <h2>Where the answer keys come from</h2>
  <div class="scroll"><table><thead><tr><th>Source</th><th>Language</th><th class="n">Test</th><th class="n">Dev</th><th>Licence</th></tr></thead><tbody>${rows.map(([k,v])=>`<tr><td><a href="${esc(D.repo)}data/sources/${esc(k)}/README.md">${esc(k)}</a></td><td>${esc(LANGS[v.language]||v.language)}</td><td class="n">${v.test}</td><td class="n">${v.dev}</td><td class="wrap sub">${esc(v.licence)}</td></tr>`).join("")}</tbody></table></div>
  <h2>Rules for runs</h2><ul><li>Local models only: CPU profile 16 GB RAM, GPU profile RAM + VRAM ≤ 16 GB; runs are compared within a benchmark round and a profile.</li><li>At most 5 LLM calls per prompt.</li><li>Tune on the dev split; test answer keys and prompts never go into few-shot examples, RAG or training.</li></ul>
  <p class="note">Full rules: <a href="${esc(D.repo)}spec/BENCHMARK_SPEC.md">spec/BENCHMARK_SPEC.md</a>.</p></div>`;
}

function route(){
  const p=location.hash.replace(/^#\/?/,"").split("/").map(decodeURIComponent);
  if(p[0]==="about")about();
  else if(p[0]==="run"&&p.length>=4)promptPage(p[1],p[2],p.slice(3).join("/"));
  else if(p[0]==="run"&&p.length===3)runPage(p[1],p[2]);
  else board();
  window.scrollTo(0,0);
}
window.addEventListener("hashchange",route);route();
}
</script></body></html>"""
