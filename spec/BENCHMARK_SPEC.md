# DiagramGPT benchmark spec

Local LLMs (16 GB or less) generate BPMN, ArchiMate and UML diagrams. Every output is compared with a **real reference
diagram**, made by a person or an organisation, read straight from its original XML file. Nothing in the references was
written or converted by us.

## 1. Constraints

- Local models only. Profile `cpu`: 16 GB RAM. Profile `gpu`: RAM + VRAM ≤ 16 GB. Runs are compared within a profile.
- At most 5 LLM calls per prompt (more = failure, 0 on everything).
- Never put test references or test prompts into few-shot examples, RAG or training data. Tune on the `dev` split.

## 2. Data

- `data/sources/<language>/<source>/` — the real diagrams, original files unchanged in `files/`, and a `README.md` with
  where they come from, the exact version, and their licence. Overview: [`data/sources/README.md`](../data/sources/README.md).
- `data/tasks/manifest.jsonl` — one task per real text + real diagram pair (built by `tools/make_text_tasks.py`):

```json
{"id": "viadee-zoo", "language": "bpmn", "category": "bpmn", "group": "bpmn/viadee-coherence", "split": "test",
 "source": "bpmn/viadee-coherence", "licence": "GPL-3.0", "title": "Zoo",
 "references": [{"file": "data/sources/bpmn/viadee-coherence/files/Experiment Data/Zoo/Zoo.bpmn"}],
 "prompts": {"en": "data/tasks/prompts/viadee-zoo.en.md", "id": "data/tasks/prompts/viadee-zoo.id.md"},
 "prompt_origin": {"en": "...", "id": "..."}, "text_coverage": {"labelled": 25, "named": 20, "coverage": 0.8},
 "size": {"elements": 35, "relationships": 33}}
```

  References: BPMN `{"file"}`; ArchiMate `{"file", "view"}`; UML `{"plantuml", "kind"}` (a PlantUML diagram written by
  people, read by `tools/xmlscore/plantuml.py`; kind = class, usecase, sequence, activity, component or deployment).
  A reference may list `"exclude"`: element ids left out of the comparison, with `"exclude_reason"` (used for the text
  annotation in which the PET/CCC19 authors pasted the prompt text onto the diagram). A task may have several
  references (e.g. all models an expert graded best); the output is scored against each and keeps the best.
- `data/tasks/prompts/<task_id>.<lang>.md` — the prompt: one fixed line naming the notation and diagram kind, a blank
  line, then the text.
  - `en`: a text people wrote about this process or system, unchanged: an exercise (Golden UML ModelSet, Camunda),
    a process description (Mangler et al., Friedrich et al. and Eid-Sabbagh et al. via viadee, PET via PMo, CCC19 via
    PMo), the documentation stored in an ArchiMate view, or the section of a repository's documentation that describes
    the diagram (UML-in-the-Wild).
  - `id`: an Indonesian translation of the English text made by Claude (AI), recorded as such in `prompt_origin`.
- Categories: `bpmn`, `archimate`, `uml-class`, `uml-usecase`, `uml-sequence`, `uml-activity`, `uml-component`,
  `uml-deployment`.
- Splits: `test` = the text names at least 70% of the diagram's labelled elements, every content word of a label
  matching a whole word of the text (`tools/text_coverage.py`, at least 4 checkable labels). ArchiMate views and mined UML
  diagrams are also read before they are accepted (`data/tasks/curation/archimate_views.json`,
  `data/sources/uml/uml-in-the-wild/selection.json`, each with the reason). `dev` = real pairs below the 70% line.
- Rounds: `tools/sample_round.py` draws 3 test tasks per category at random (spread across source models) and writes
  `data/tasks/rounds/<round>.json` with the seed. Every model in a round runs the same tasks; runs record the round in
  `run.json` and are scored on the round's tasks only. The leaderboard compares runs within a round.
- `data/tasks/template/`: the earlier element-list prompts (generated from the answer key), kept for reference and for
  later datasets, not scored.

## 3. Output format

The output is the same kind of file as the reference, in the language's standard XML format:

| Language | Format | Extension |
|---|---|---|
| BPMN | BPMN 2.0 XML (OMG BPMN 2.0.2), valid against `schema/xsd/bpmn/BPMN20.xsd`, with BPMN DI (a `BPMNShape` with `dc:Bounds` for every element, a `BPMNEdge` for every flow) | `.bpmn` |
| ArchiMate | Open Group ArchiMate Model Exchange File Format 3.1, valid against `schema/xsd/archimate/archimate3_Diagram.xsd`, with one view holding the diagram (nodes with `x y w h`, connections) | `.xml` |
| UML | UML 2.5 model in XMI (Eclipse UML2 `.uml` or OMG XMI): `uml:Model` with the elements and relationships of the diagram | `.uml` |

A run folder:

```
runs/<run_id>/run.json          {"run_id", "person", "profile": "cpu"|"gpu", "model", "approach", "langs": ["en"], ...}
runs/<run_id>/log.jsonl         one line per prompt: {"task_id", "lang", "seconds", "llm_calls", "finish_reason"}
runs/<run_id>/out/<task_id>.<lang>.<ext>
```

## 4. Scoring (`tools/xmlscore/`, `tools/run_all.py`)

Both files are read with the standard's own names: BPMN tag names, ArchiMate `xsi:type` values, UML metaclasses from
`xmi:type`. Each reader's docstring states exactly what it reads (`tools/xmlscore/bpmn.py`, `archimate.py`, `uml.py`).
What a reference diagram contains is **what is drawn**: BPMN elements and flows with BPMN DI, the nodes and connections
of an ArchiMate view, the shapes and connectors of a Papyrus diagram.

| Metric | Meaning |
|---|---|
| `valid` | parses and validates against the official XSD (UML: parses and contains UML elements; the OMG publishes no XSD for UML models) |
| `cutoff` | the XML ends early or the model stopped on its length limit (lower is better) |
| `element_f1` | elements of the output paired with elements of the reference |
| `relation_f1` | relationships paired: same type, both ends paired |
| `nesting_f1` | parent/child containment reproduced (lanes, pools, sub-processes, nested ArchiMate nodes, UML ownership); empty when neither nests |
| `layout_match` | share of the reference's pairwise left/right and above/below relations reproduced (BPMN, ArchiMate); 0 without positions |
| `syntax` | **syntactic accuracy**: mean of the schema part (share of XML elements without an XSD error) and the rules part (share of rule checks passed), see section 5 |
| `match` | headline: mean of `element_f1` and `relation_f1` |

**Pairing elements (the one rule that is ours, since a model cannot know the reference's ids):** only elements of the
same type pair. Type is the standard's name, plus the attributes that change the symbol (BPMN event definitions,
`cancelActivity="false"`, `isInterrupting="false"`; ArchiMate `accessType`, `isDirected`; UML `Pseudostate.kind`,
`Message.messageSort`, association `aggregation`). Labels are compared with max(fuzzy ratio, multilingual embedding
cosine), threshold 0.7. Assignment is one-to-one (Hungarian), with near-ties broken by agreeing neighbours; unlabelled
elements (gateways, start events, pseudostates) pair by their neighbours. Pairing by exact type was kept over pairing
BPMN flow nodes by their official supertype (activity/event/gateway in Semantic.xsd) because it agrees better with
expert grades (Spearman 0.35 vs 0.25 on 219 graded models, `docs/scoring-validation.md`).

## 5. Syntactic accuracy: where every rule comes from

| Language | Schema | Rules |
|---|---|---|
| BPMN | OMG BPMN 2.0.2 XSDs (`schema/xsd/bpmn/`) | 11 rules quoted from the BPMN 2.0.2 specification (formal/2013-12-09) with page numbers, e.g. p.244 "A Start Event MUST NOT be a target for Sequence Flows"; p.119 "A Message Flow MUST connect two separate Pools"; p.289 "A Gateway MUST have either multiple incoming Sequence Flows or multiple outgoing Sequence Flows". Full list: `RULES` in `tools/xmlscore/bpmn.py` |
| ArchiMate | Open Group exchange-format XSDs 3.1 + Dublin Core (`schema/xsd/archimate/`) | every relationship must be allowed between its source and target concepts by the ArchiMate 3.2 relationship table as implemented in Archi (`schema/rules/archimate/relationships.xml`, version="3.2", MIT, copyright includes The Open Group). The specification's Appendix B needs a login, so the table has not been checked against it |
| UML | none exists | OCL constraints of the OMG's `UML.xmi` (UML 2.5.1), quoted with their text and OCL at run time, e.g. `Pseudostate-initial_vertex` "An initial Vertex can have at most one outgoing Transition.", `FinalState-no_outgoing_transitions`, `DecisionNode-incoming_outgoing_edges`, `Actor-associations`; and required references (lower bounds read from `UML.xmi`, e.g. `Transition::source`) that must resolve |

Every failed check is reported with its rule, the quoted source and the element.

## 6. Control baselines (`baselines/`)

One LLM call per prompt, against any local OpenAI-compatible server. Type names come from the official schemas (BPMN
XSD, Archi's exchange-format mapping) or the real diagrams (UML), never from a list written by us.

| `--method` | What it does |
|---|---|
| `plain` | prompt + the format's rules and type names; the model writes the XML |
| `constrained` | same, but a GBNF grammar (llama.cpp) forces well-formed XML whose element names are the format's own (from the XSDs / UML.xmi) |
| `json` | the model lists elements and relationships as JSON (schema-constrained); `baselines/build.py` writes the XML with an automatic layered layout |

## 7. Known limitations

- The dev split is a choice (the openly licensed part of EA ModelSet and Lindholmen).
- UML diagram elements are the metaclasses real diagrams draw in most models; Property is out (most Properties are
  undrawn association ends), so the parts of composite-structure diagrams and their connectors are not compared.
- The JSON baseline cannot write BPMN choreography tasks validly (they need participant references the JSON lacks).

## 8. Checks of the scorer

`docs/scoring-validation.md` (from `tools/validate_scoring.py`): every reference compared with itself, agreement with
expert grades (Mangler et al.: 223 BPMN models graded 0-5), and Camunda training participants scored against
Camunda's model solution. Tests on real files and controlled edits: `tools/tests/test_xmlscore.py`.
