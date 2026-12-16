# DiagramGPT Benchmark

Benchmark for local LLMs (16 GB or less) that generate BPMN, ArchiMate and UML diagrams. Every output is compared with a
**real reference diagram**, read straight from its original XML file. Full rules: [`spec/BENCHMARK_SPEC.md`](spec/BENCHMARK_SPEC.md).

## What's here
| Folder | Contents |
| --- | --- |
| `data/sources/` | The real diagrams: original files unchanged, with source, version and licence per folder ([overview](data/sources/README.md)) |
| `data/tasks/` | `manifest.jsonl` (one task per real text + real diagram, split test/dev), `prompts/` (`en` = the text people wrote, `id` = its translation by Claude), `rounds/` (the randomly drawn tasks of each benchmark round), `template/` (old element-list prompts, not scored) |
| `schema/` | Official XSDs (OMG BPMN 2.0.2, Open Group ArchiMate exchange format) and the ArchiMate relationship table ([provenance](schema/README.md)) |
| `tools/xmlscore/` | The scorer: readers for BPMN / ArchiMate / UML XML, pairing, syntactic accuracy |
| `tools/` | `run_all.py` (score a run), `make_tasks.py` (build the manifest), `validate_scoring.py`, leaderboard |
| `docs/scoring-validation.md` | How the scorer behaves on real diagrams, including agreement with expert grades |
| `books/` | Specification PDFs (not committed, see step 2) |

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

Never commit the PDFs (already in `.gitignore`; the licences forbid it).

### 3. Build your pipeline
- Any model, runtime and approach. Put your code in `approaches/<yourname>/`.
- Local only: profile `cpu` (16 GB RAM) or `gpu` (RAM + VRAM ≤ 16 GB). Max 5 LLM calls per prompt.
- Develop on the `dev` split (`"split": "dev"` in the manifest). Never put test references or prompts into few-shot, RAG or training data.
- Output the reference's own format: BPMN 2.0 XML with BPMN DI (`.bpmn`), ArchiMate exchange XML with one view (`.xml`),
  UML in XMI (`.uml`). Save as `runs/<run_id>/out/<task_id>.<lang>.<ext>`, plus `run.json` and `log.jsonl` (spec section 3).

### 4. Score a run
```bash
python3 tools/run_all.py runs/<run_id> --split test               # every task (a round's run: that round's tasks)
python3 tools/run_all.py runs/<run_id> --split dev --tasks 'golden-*' # a subset
python3 tools/leaderboard.py --split test
```
Writes `runs/<run_id>/scores.<split>.csv` (one row per prompt), `summary`, `report` and `details` (what paired, what
was missed or added, which notation rules failed, with the quoted rule). The first run downloads a small multilingual
embedding model (~240 MB) to `~/.cache/diagramgpt/`.

| Metric | How |
| --- | --- |
| valid | parses and passes the official XSD |
| cutoff (lower is better) | truncated XML, or `finish_reason: length` |
| element_f1, relation_f1 | elements paired with the reference's by type and label; relationships by type and paired ends |
| nesting_f1 | containment reproduced (lanes, pools, sub-processes, nested nodes, UML ownership) |
| layout_match | the reference's left/right and above/below relations reproduced (none for UML: PlantUML has no positions) |
| syntax | syntactic accuracy: official XSD + rules quoted from the BPMN spec, the ArchiMate 3.2 relationship table and the OCL constraints of OMG's `UML.xmi` |
| match | mean of element F1 and relation F1 (the leaderboard's order) |

A missing output scores 0. More than 5 LLM calls on one prompt is a failure (0 on everything).

### 5. Control baselines
Three fixed approaches every idea should beat, one LLM call per prompt, against any local OpenAI-compatible server
(llama.cpp `llama-server`, Ollama, LM Studio):

| `--method` | What it does |
| --- | --- |
| `plain` | prompt + the format's rules and type names; the model writes the XML |
| `constrained` | same, but a GBNF grammar forces well-formed XML with the format's own element names (llama.cpp only) |
| `json` | the model lists elements and relationships as JSON (schema-constrained); code writes the XML and lays it out |

```bash
llama-server -m <model>.gguf -c 16384 --port 8080
python3 baselines/run_baseline.py --method plain --model <name> --person A --profile gpu --split dev --langs en,id
python3 tools/run_all.py runs/A-<name>-plain-greedy --split dev
python3 baselines/run_baseline.py --method plain --model <name> --person A --profile gpu --round round-001  # a round
```
A benchmark round (`data/tasks/rounds/round-NNN.json`, drawn with `python3 tools/sample_round.py`) is 3 random test
tasks per category; runs of the same round are compared with each other.
Ollama: add `--endpoint http://localhost:11434/v1` (plain and json only). Re-running resumes.

### 6. Submit to the leaderboard (one command)
Put your approach in `approaches/<you>/approach.py` (copy `approaches/example/`): one function
`generate(prompt, task, lang)` that returns the diagram file (and optionally how many LLM calls it made). Then:

```bash
python3 submit.py approaches/<you>/approach.py --person <you> --profile gpu
```
Or a control baseline on your own server:
```bash
python3 submit.py --baseline plain --model <name> --endpoint http://localhost:8080/v1 --person <you> --profile gpu
```
`submit.py` puts you on your branch, merges the latest `main`, runs every prompt of the latest benchmark round
(English and Indonesian), scores the run locally, then commits `runs/<run_id>/` and pushes. The leaderboard
workflow scores it on GitHub and the page updates in a few minutes. Re-running resumes; `--no-push` only runs and
scores locally. On Windows use `python` instead of `python3`.

### 7. Live leaderboard (what happens after a push)
Push your run folder (`runs/<run_id>/` with `out/`, `run.json`, `log.jsonl`) to your branch. A GitHub Action scores it
with `main`'s harness and reference diagrams, then updates [`LEADERBOARD.md`](LEADERBOARD.md) and the leaderboard web
page (GitHub Pages). Your branch needs `.github/workflows/leaderboard.yml`, so merge `main` into it first.

## Rules
- Do not edit `data/`, `schema/`, `spec/` or `tools/`. Found a problem in a source or task? Report it in the group.
- Main run: temperature 0. Final: + 2 runs at temperature 0.7, seeds 1 and 2.
