#!/usr/bin/env python3
"""Write the leaderboard web page (site/index.html) from leaderboard/runs/<run>/summary|scores|details.<split>.*.

One table per split and hardware profile; click a run to see every prompt's scores, and a prompt to see what paired
with the reference, what was missed or added, and which notation rules failed (with the quoted rule).
"""
import csv
import json
import time
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
METRICS = ["valid", "cutoff", "element_f1", "relation_f1", "nesting_f1", "layout_match", "syntax", "match"]
NAMES = {"valid": "Valid", "cutoff": "Cutoff", "element_f1": "Element F1", "relation_f1": "Relation F1",
         "nesting_f1": "Nesting F1", "layout_match": "Layout", "syntax": "Syntax", "match": "Match"}


def _num(v):
    try:
        return None if v in (None, "", "None") else float(v)
    except ValueError:
        return None


def _slim(det):
    r = det.get("readable") or {}
    s = det.get("syntax") or {}
    return {"readable": {k: v[:150] for k, v in r.items()},
            "syntax": {"schema": s.get("schema"), "rules": s.get("rules"), "schema_errors": s.get("schema_errors", [])[:20],
                       "rules_summary": s.get("rules_summary", {}), "failed": s.get("failed", [])[:60]},
            "parse_error": det.get("parse_error"), "notes": det.get("reader_notes", [])[:20]}


def write(runs_dir, out):
    data = {}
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
                        rows.append({k: (_num(r.get(k)) if k in METRICS else r.get(k)) for k in
                                     ["task_id", "lang", "language", "source", "fail_reason", *METRICS]})
            df = d / f"details.{split}.json"
            det = {k: _slim(v) for k, v in json.loads(df.read_text()).items()} if df.exists() else {}
            runs.append({"dir": d.name, "run": s.get("run", {}), "overall": s.get("overall", {}),
                         "branch": s.get("branch", ""), "scored_at": s.get("scored_at", ""), "rows": rows,
                         "details": det})
        if runs:
            data[split] = runs
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    out.write_text(PAGE.replace("__DATA__", payload).replace("__UPDATED__", escape(time.strftime("%Y-%m-%d %H:%M UTC",
                                                                                              time.gmtime())))
                   .replace("__METRICS__", json.dumps([[m, NAMES[m]] for m in METRICS])))


PAGE = r"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>DiagramGPT leaderboard</title>
<style>
:root{--bg:#fafaf9;--fg:#1c1917;--mut:#78716c;--line:#e7e5e4;--g:#15803d;--m:#b45309;--b:#b91c1c}
@media (prefers-color-scheme:dark){:root{--bg:#1c1917;--fg:#f5f5f4;--mut:#a8a29e;--line:#44403c}}
body{margin:0;font:14px/1.45 system-ui,sans-serif;background:var(--bg);color:var(--fg)}
main{max-width:1200px;margin:0 auto;padding:24px}
h1{font-size:22px;margin:0 0 4px}h2{font-size:17px;margin:28px 0 8px}h3{font-size:15px;margin:18px 0 6px}
p.mut,.mut{color:var(--mut)}table{border-collapse:collapse;width:100%;margin:6px 0 14px}
th,td{border-bottom:1px solid var(--line);padding:5px 8px;text-align:left;vertical-align:top}
th{font-weight:600;font-size:12px;color:var(--mut)}td.n{font-variant-numeric:tabular-nums}
.g{color:var(--g)}.m{color:var(--m)}.b{color:var(--b)}tr.click{cursor:pointer}tr.click:hover{background:rgba(120,113,108,.08)}
.tabs button{border:1px solid var(--line);background:none;color:var(--fg);padding:5px 12px;border-radius:6px;cursor:pointer;margin-right:6px}
.tabs button.on{background:var(--fg);color:var(--bg)}code{font-size:12px}ul{margin:4px 0 10px 18px;padding:0}li{margin:1px 0}
.box{border:1px solid var(--line);border-radius:8px;padding:10px 14px;margin:10px 0}footer{margin-top:30px;color:var(--mut);font-size:12px}
</style></head><body><main>
<h1>DiagramGPT leaderboard</h1>
<p class="mut">Each model output is compared with the real reference diagram's XML: elements and relationships paired by type and label,
containment, layout, and syntactic accuracy against the official XSD and rules quoted from the specifications. Runs are compared only within a hardware profile.</p>
<div class="tabs" id="tabs"></div><div id="view"></div>
<footer>Updated __UPDATED__ &middot; metrics 0&ndash;1 (cutoff: lower is better) &middot; match = mean of element F1 and relation F1</footer>
</main><script>
const DATA=__DATA__, M=__METRICS__;
const esc=s=>String(s??"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const f=v=>v==null?"–":(+v).toFixed(3), cls=(k,v)=>v==null?"":k==="cutoff"?(v<=.05?"g":v<=.2?"m":"b"):(v>=.8?"g":v>=.5?"m":"b");
let split=Object.keys(DATA)[0]||"test";
function tabs(){document.getElementById("tabs").innerHTML=Object.keys(DATA).map(s=>`<button class="${s===split?"on":""}" data-s="${s}">${s} split</button>`).join("");
 document.querySelectorAll("#tabs button").forEach(b=>b.onclick=()=>{split=b.dataset.s;tabs();board();});}
function board(){const runs=DATA[split]||[];if(!runs.length){view.innerHTML="<p>No runs yet.</p>";return;}
 const profs=[...new Set(runs.map(r=>r.run.profile||"?"))].sort();let h="";
 for(const p of profs){const rs=runs.filter(r=>(r.run.profile||"?")===p).sort((a,b)=>(b.overall.match||0)-(a.overall.match||0));
  h+=`<h2>Profile: ${esc(p)}</h2><table><tr><th>#</th><th>run</th><th>model</th><th>approach</th><th>n</th><th>failed</th>${M.map(m=>`<th>${m[1]}</th>`).join("")}</tr>`;
  rs.forEach((r,i)=>{h+=`<tr class="click" data-d="${esc(r.dir)}"><td>${i+1}</td><td>${esc(r.run.run_id||r.dir)}<div class="mut">${esc(r.run.person||"")} ${esc(r.branch)}</div></td><td>${esc(r.run.model)}</td><td>${esc(r.run.approach)}</td><td class="n">${r.overall.n??"–"}</td><td class="n">${r.overall.failed??"–"}</td>${M.map(m=>`<td class="n ${cls(m[0],r.overall[m[0]])}">${f(r.overall[m[0]])}</td>`).join("")}</tr>`;});
  h+="</table>";}
 view.innerHTML=h;document.querySelectorAll("tr.click").forEach(t=>t.onclick=()=>runView(t.dataset.d));}
function runView(dir){const r=DATA[split].find(x=>x.dir===dir);let h=`<p><a href="#" id="back">&larr; all runs</a></p><h2>${esc(r.run.run_id||dir)}</h2><p class="mut">${esc(r.run.model)} &middot; ${esc(r.run.approach)} &middot; scored ${esc(r.scored_at)}</p>`;
 h+=`<table><tr><th>task</th><th>lang</th><th>language</th>${M.map(m=>`<th>${m[1]}</th>`).join("")}<th>problem</th></tr>`;
 for(const x of r.rows){h+=`<tr class="click" data-k="${esc(x.task_id+"|"+x.lang)}"><td>${esc(x.task_id)}</td><td>${esc(x.lang)}</td><td>${esc(x.language)}</td>${M.map(m=>`<td class="n ${cls(m[0],x[m[0]])}">${f(x[m[0]])}</td>`).join("")}<td class="mut">${esc(x.fail_reason)}</td></tr>`;}
 h+="</table><div id='det'></div>";view.innerHTML=h;back.onclick=e=>{e.preventDefault();board();};
 document.querySelectorAll("tr.click").forEach(t=>t.onclick=()=>detail(r,t.dataset.k));}
function list(title,xs,fmt){return `<h3>${title} (${xs.length})</h3>`+(xs.length?`<ul>${xs.map(x=>`<li>${fmt(x)}</li>`).join("")}</ul>`:"<p class='mut'>none</p>");}
function detail(r,k){const d=r.details[k]||{},R=d.readable||{},S=d.syntax||{};const [task,lang]=k.split("|");
 let h=`<div class="box"><h3>${esc(task)} (${esc(lang)})</h3>`;
 if(d.parse_error)h+=`<p class="b">Output does not parse: ${esc(d.parse_error)}</p>`;
 h+=list("Paired with the reference",R.paired||[],x=>`<code>${esc(x[0])}</code> ${esc(x[1])} &rarr; ${esc(x[2])}`);
 h+=list("In the reference, missing from the output",R.missed_elements||[],x=>`<code>${esc(x[0])}</code> ${esc(x[1])}`);
 h+=list("In the output, not in the reference",R.extra_elements||[],x=>`<code>${esc(x[0])}</code> ${esc(x[1])}`);
 h+=list("Relationships missing",R.missed_relations||[],x=>`<code>${esc(x[0])}</code> ${esc(x[1])} &rarr; ${esc(x[2])}`);
 h+=list("Relationships added",R.extra_relations||[],x=>`<code>${esc(x[0])}</code> ${esc(x[1])} &rarr; ${esc(x[2])}`);
 h+=`<h3>Syntactic accuracy</h3><p>schema part: ${f(S.schema)} &middot; rules part: ${f(S.rules)}</p>`;
 if((S.schema_errors||[]).length)h+=`<ul>${S.schema_errors.map(e=>`<li><code>${esc(e)}</code></li>`).join("")}</ul>`;
 const rs=Object.entries(S.rules_summary||{});if(rs.length)h+=`<table><tr><th>rule</th><th>passed</th><th>failed</th><th>source</th></tr>${rs.map(([n,v])=>`<tr><td><code>${esc(n)}</code></td><td class="n">${v.passed}</td><td class="n ${v.failed?"b":""}">${v.failed}</td><td class="mut">${esc(v.source)}</td></tr>`).join("")}</table>`;
 h+=list("Failed checks",S.failed||[],x=>`<code>${esc(x.rule)}</code> on <code>${esc(x.element)}</code> ${esc(x.detail)}`);
 h+=`<p><a href="runs/${encodeURIComponent(r.dir)}/out/">output files</a></p></div>`;det.innerHTML=h;det.scrollIntoView({behavior:"smooth"});}
tabs();board();
</script></body></html>"""
