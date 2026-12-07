# DiagramGPT Benchmark Spec (frozen at Day 1 sign-off)

Plan doc: https://claude.ai/artifact/Lt3m4SYbft4Hjdrc1oKZju

## 1. Task layout

```
data/
  cases/<case_id>/case.md          shared background of a fresh case (EN)
  tasks/<task_id>/
    task.json                      metadata (format below)
    key.json                       answer key = graph JSON (format below)
    prompt.en.md                   the exact text a pipeline receives (English)
    prompt.id.md                   the same in Bahasa Indonesia
  dev/<task_id>/...                dev set, same files; the ONLY data you may tune on
```

`task_id`: lowercase, `[a-z0-9_-]`, e.g. `fresh-puskesmas-uml_class`, `pet-bpmn_basic-007`, `miwg-bpmn_advanced-a_2_0`, `archisurance-archimate-layered`.

### task.json
```json
{
  "id": "fresh-puskesmas-uml_class",
  "diagram_type": "uml_class",            // a key of schema/vocab.yaml
  "source": "fresh",                       // fresh | pet | miwg | archisurance | uml_public | dev
  "case_id": "puskesmas",                  // fresh/dev cases only, else null
  "difficulty": "M",                       // S <= 10 nodes, M 11-25, L > 25 (computed from key.json)
  "origin": "written for this benchmark",  // citation / URL / file the key came from
  "license": "own work"                    // e.g. "CC BY-SA 3.0", "MIT"
}
```

### key.json (answer key = graph JSON)
```json
{
  "diagram_type": "uml_class",
  "nodes": [
    {"id": "n1", "type": "class", "label": "Patient", "label_id": "Pasien",
     "parent": null, "attributes": ["nik: String"], "operations": []}
  ],
  "edges": [
    {"id": "e1", "type": "association", "source": "n1", "target": "n2",
     "label": "registers", "label_id": "mendaftar", "order": null}
  ]
}
```
Rules:
- `type` must be in `schema/vocab.yaml` for that diagram type.
- `source`/`target`/`parent` must be ids of nodes in the same file.
- `parent` = containment (lane in pool, element in partition/boundary/composite state/fragment).
  A BPMN `boundaryEvent`'s parent is the activity it is attached to. A message-only (black-box) pool has no child nodes; messageFlows connect to the pool itself.
- `order` is required (1, 2, 3...) on every message edge of `uml_sequence`, otherwise null.
- `label_id` (Indonesian) is filled in when the Indonesian prompt is written.
- `attributes`/`operations` only for class/interface/enumeration; optional and not scored in the MVP.
- Labels: short, as a person would write them on the diagram ("Verify BPJS card", not a sentence).
- No two nodes in one key may share the same type and label (empty-label gateways/forks are fine).

### Edge direction (source -> target), used by keys AND outputs
| Diagram | Edge type | source | target |
| --- | --- | --- | --- |
| BPMN | sequenceFlow | from node | to node |
| BPMN | messageFlow | sender (pool or node) | receiver (pool or node) |
| BPMN | association | artifact/data | activity |
| UML class | generalization | subclass | superclass |
| UML class | realization | implementing class | interface |
| UML class | composition, aggregation | whole (diamond end) | part |
| UML class | association, dependency | navigable-from / client | navigable-to / supplier |
| UML sequence | any message | sender lifeline | receiver lifeline |
| UML activity | controlFlow, objectFlow | from node | to node (guard in `label`) |
| UML use case | association | actor | use case |
| UML use case | include | base use case | included use case |
| UML use case | extend | extending use case | base use case |
| UML use case | generalization | child | parent |
| UML state | transition | from state | to state (`trigger [guard] / effect` in `label`) |
| UML component | provides / requires | component | providedInterface / requiredInterface |
| UML component | assembly | requiring component | providing component |
| UML component | dependency, realization | client | supplier |
| ArchiMate | Serving | the element that serves | the element served |
| ArchiMate | Realization | realizing element | realized element |
| ArchiMate | Assignment | active structure / actor | behavior / role |
| ArchiMate | Access | behavior | passive object |
| ArchiMate | Composition, Aggregation | whole | part |
| ArchiMate | Triggering, Flow, Influence | from | to |
| ArchiMate | Specialization | specific | general |

## 2. Prompts
- `prompt.en.md` is self-contained: background + what to draw ("Create a UML class diagram of ...").
- It names **every** node label of key.json verbatim (case-insensitive) and describes every edge.
  `tools/check_coverage.py` enforces the labels. Exception: `pet` tasks, whose prompt is the original
  expert-written process text (labels there are annotations of that text, not quotes).
- It does NOT mention draw.io, XML, `dgType` or any output format: pipelines handle that.
- `prompt.id.md` is a faithful Indonesian translation and uses each node's `label_id` verbatim.

## 3. Pipeline output convention (what every approach must produce)
One draw.io file per prompt: `runs/<run_id>/out/<task_id>.<lang>.drawio`.
- Uncompressed `<mxfile><diagram><mxGraphModel><root>...` XML, valid against `schema/drawio.xsd`.
- Every node is an `mxCell vertex="1"`, every edge an `mxCell edge="1"` with `source` and `target`.
- Every node and edge carries its type in the style string: `style="...;dgType=class;"` using the
  names in `schema/vocab.yaml`. Containment uses the mxCell `parent` attribute.
- Sequence messages add `dgOrder=1;` etc. to the style.
- Label = the `value` attribute (HTML is stripped before scoring).

### runs/<run_id>/run.json
```json
{"run_id": "A-qwen14b-repair-greedy", "person": "A", "profile": "gpu",   // gpu | cpu
 "model": "qwen2.5-coder-14b-instruct-q4_k_m.gguf", "runtime": "llama.cpp b4500",
 "approach": "one line", "layout": "model-layout",                       // or tool-layout
 "temperature": 0, "seed": 0, "max_new_tokens": 8192, "context": 16384,
 "langs": ["en", "id"], "peak_mem_gb": 11.2}
```
Plus `runs/<run_id>/log.jsonl`: one line per prompt `{"task_id","lang","seconds","llm_calls","finish_reason"}`.

## 4. Fixed rules
- Local only. Hardware profile `cpu` (16GB RAM, no GPU) or `gpu` (RAM + VRAM <= 16GB). Compared only within a profile.
- Any model, runtime, approach. Max 5 LLM calls per prompt; more = failure.
- Main run: temperature 0. Final: + 2 runs with temperature 0.7, seeds 1 and 2.
- Tune only on `data/dev`. Never put test prompts or keys into few-shot, RAG or training data.
- Auto-layout allowed; set `layout` in run.json.

## 5. Metrics (computed by the shared harness)
1. Valid XML: parses + passes `schema/drawio.xsd`.
2. Link integrity: every edge's source/target exists among the file's vertices.
3. Cutoff: finish_reason = length, or unclosed root, or placeholder text ("...", "rest omitted"). Lower is better.
4. Node/edge F1 vs key.json: same-type nodes matched one-to-one by label similarity (fuzzy + multilingual embedding); edges scored on matched endpoints and type.
5. Render: draw.io CLI exports a non-blank PNG.
6. Layout 0-100: penalties for overlapping boxes, edges through boxes, edge crossings, wasted space, labels wider than their box.
