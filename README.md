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
git checkout claude/jolly-johnson-rc435m
git checkout -b <yourname>
pip install lxml pyyaml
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

Full scoring (node/edge F1, render to PNG, layout score, CSV report) comes with the Day 2 harness.
Outputs saved in the format above can be scored as soon as it lands; no need to re-run.

## Rules
- Do not edit `data/`, `schema/`, `spec/` or `tools/`. Found a problem in a task or key? Report it in the group.
- Never put test prompts or keys into few-shot, RAG or training data.
- Main run: temperature 0. Final: + 2 runs at temperature 0.7, seeds 1 and 2.
