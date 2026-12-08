# DiagramGPT Benchmark

Benchmark for local LLMs (16GB or less) that generate BPMN, UML and ArchiMate diagrams as draw.io XML.
Full rules: [`spec/BENCHMARK_SPEC.md`](spec/BENCHMARK_SPEC.md).

## What's here
| Folder | Contents |
| --- | --- |
| `data/tasks/` | 107 test tasks (prompt EN + ID, answer key). **Never tune on these.** |
| `data/dev/` | 20 dev tasks. The only data you may tune, few-shot or RAG on. |
| `data/cases/` | Background of the 6 fresh case studies |
| `schema/` | Allowed types per diagram (`vocab.yaml`), draw.io XSD, example outputs |
| `spec/` | Benchmark spec + worked example task |
| `tools/` | Checkers and helpers |
| `books/` | Reference books (PDFs not committed, see step 2) |

## Getting started

### 1. Clone and make your own branch
```bash
git clone https://github.com/ProsperousJoy/DiagramGPT.git
cd DiagramGPT
git checkout -b <yourname>
pip install -r requirements.txt
```

### 2. Get the books (all go in `books/`)
| Book | How |
| --- | --- |
| BPMN 2.0.2, UML 2.5.1 | `bash tools/get_books.sh` (Windows: Git Bash), or download https://www.omg.org/spec/BPMN/2.0.2/PDF → `books/BPMN-2.0.2.pdf` and https://www.omg.org/spec/UML/2.5.1/PDF → `books/UML-2.5.1.pdf` |
| ArchiMate 3.2 | Free Open Group account, download PDF → `books/ArchiMate-3.2.pdf`. Online: https://pubs.opengroup.org/architecture/archimate32-doc/ |
| TOGAF 10 | Same account, https://www.opengroup.org/togaf → `books/` |
| Larman, *Applying UML and Patterns* 3rd ed. | Optional, if you own it → `books/private/` |

The books are optional supplements for your approach. Answer keys do not depend on them
(keys are checked against the spec rules by `tools/check_notation.py`).
Never commit the PDFs (already in `.gitignore`; the licenses forbid it).

### 3. Build your pipeline
- Any model, runtime and approach. Put your code in `approaches/<yourname>/`.
- Local only: profile `cpu` (16GB RAM) or `gpu` (RAM + VRAM ≤ 16GB). Max 5 LLM calls per prompt.
- Run on `data/dev/` while developing.
- Save outputs as `runs/<run_id>/out/<task_id>.<lang>.drawio`, plus `run.json` and `log.jsonl` (spec section 3).
  Every node/edge needs `dgType=<type>;` in its style; sequence messages also `dgOrder=N;`.

### 4. Check your outputs (works now)
```bash
python3 tools/validate_drawio.py runs/<run_id>/out/<file>.drawio --type uml_class
python3 tools/drawio_to_graph.py runs/<run_id>/out/<file>.drawio
```
The first checks valid XML, link integrity, `dgType` and cutoff. The second converts your output to the
`key.json` format so you can compare it with `data/dev/<task_id>/key.json`.

### 5. Score a run (all 6 metrics)
```bash
pip install -r requirements.txt
playwright install chromium          # skip if you have the draw.io desktop app on PATH
python3 tools/run_all.py runs/<run_id> --split dev
python3 tools/leaderboard.py --split dev
```
Writes `runs/<run_id>/scores.dev.csv` (one row per prompt), `summary.dev.json` and `report.dev.md`
(means overall and by language, diagram type, source, difficulty). Use `--no-render` to skip the PNG step.
The first run downloads a small multilingual embedding model (~240 MB) and the draw.io viewer (5 MB)
to `~/.cache/diagramgpt/`.

| Metric | How |
| --- | --- |
| valid | parses and passes `schema/drawio.xsd` |
| link_integrity | every edge's source/target is a vertex in the file |
| cutoff (lower is better) | truncated file, placeholder text ("...", "rest omitted"), or `finish_reason: length` |
| node_f1, edge_f1 | nodes matched one-to-one within the same `dgType` by label (fuzzy + multilingual embedding, threshold 0.7; unlabelled gateways/events by their neighbours); edges by type + matched endpoints |
| render | draw.io CLI, or draw.io's own viewer in headless Chromium, gives a non-blank PNG |
| layout 0-100 | penalties: overlapping boxes 25, edges through boxes 20, crossings 20, wasted space 15, labels wider than their box 20 (uses the routed edges from the render) |

A missing output scores 0. More than 5 LLM calls on one prompt is a failure (0 on everything).

### 6. Control baselines
Three fixed approaches every idea should beat, all one LLM call per prompt, run against any
local OpenAI-compatible server (llama.cpp `llama-server`, Ollama, LM Studio):

| `--method` | What it does |
| --- | --- |
| `plain` | task prompt + output-format rules, no examples or checks; the model writes the XML |
| `constrained` | same, but a GBNF grammar forces well-formed draw.io XML (llama.cpp server only) |
| `json` | the model lists nodes and edges as JSON (schema-constrained); code builds the XML and lays it out |

```bash
llama-server -m <model>.gguf -c 16384 --port 8080
python3 baselines/run_baseline.py --method plain --model <name> --person A --profile gpu --split dev
python3 tools/run_all.py runs/A-<name>-plain-greedy --split dev
```
Ollama: add `--endpoint http://localhost:11434/v1` (plain and json only). Re-running resumes.
`tools/key_to_drawio.py` turns a key into a perfect output; use it to see what a correct file looks like.

### 7. Live leaderboard
Push your run folder (`runs/<run_id>/` with `out/`, `run.json`, `log.jsonl`; `raw/` and `png/` stay local) to your branch.
A GitHub Action scores it with `main`'s harness and answer keys, then updates
[`LEADERBOARD.md`](LEADERBOARD.md) and the leaderboard web page (GitHub Pages) within a few minutes.
Your branch needs `.github/workflows/leaderboard.yml`, so merge `main` into it first.

## Rules
- Do not edit `data/`, `schema/`, `spec/` or `tools/`. Found a problem in a task or key? Report it in the group.
- Never put test prompts or keys into few-shot, RAG or training data.
- Main run: temperature 0. Final: + 2 runs at temperature 0.7, seeds 1 and 2.
