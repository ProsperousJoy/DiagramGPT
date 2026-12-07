# OMG BPMN MIWG test suite (bpmn_advanced source)

## Source
- Repository: https://github.com/bpmn-miwg/bpmn-miwg-test-suite (branch `master`), the BPMN Model Interchange
  Working Group test suite. Reference models are read from `Reference/<id>.bpmn` at
  `https://raw.githubusercontent.com/bpmn-miwg/bpmn-miwg-test-suite/master/Reference/`.
- License: Creative Commons Attribution 3.0 Unported (CC BY 3.0), as stated in the repository `LICENSE.txt`
  and in the README. Attribution is required; `task.json` `origin` gives the URL of each reference file.
- Exporter of each reference model is named in the upstream `test-case-structure.json`; not fetched here.

## Files used
Downloaded to a scratch folder (not in the repo), then converted:

| Task id | Reference file | Nodes | Notes |
| --- | --- | --- | --- |
| a_1_0 | A.1.0.bpmn | 5 | sequence only (trivial, kept to reach 10) |
| a_2_0 | A.2.0.bpmn | 8 | two exclusive gateways |
| a_2_1 | A.2.1.bpmn | 8 | gateways with default and conditional flows |
| a_3_0 | A.3.0.bpmn | 10 | boundary events on a collapsed sub-process |
| a_4_0 | A.4.0.bpmn | 20 | pool, lanes in an unnamed pool, expanded sub-processes, message flows |
| a_4_1 | A.4.1.bpmn | 22 | two pools, lanes, expanded sub-processes, message flows |
| b_1_0 | B.1.0.bpmn | 35 | descriptive conformance: 2 pools, lanes, timer/message events, call activities, data |
| c_1_0 | C.1.0.bpmn | 26 | two pools, three lanes, message flows, event-based gateway |
| c_1_1 | C.1.1.bpmn | 13 | single process, data objects, German task names |
| c_7_0 | C.7.0.bpmn | 17 | one pool, two lanes, parallel gateways, data objects |

Reference models checked but not used: C.2.0, C.3.0, C.6.0 have unnamed boundary or error end events
(`check_keys.py` rejects an empty label on those types); C.4.0, C.5.0, C.8.0 and C.8.1 contain duplicate
type+label pairs that would need awkward "(n)" names in the prompt; B.2.0 has 100 nodes. The
multi-diagram files (C.4.0, C.5.0) are converted whole. The `Reference/*.png` pictures are not stored;
A.4.0 was checked against its picture only to confirm the unnamed pool.

## Conversion (`convert_miwg.py`)
Run as `python3 -I data/sources/miwg/convert_miwg.py <file.bpmn> <out/key.json>`.

- `participant` -> `pool` (label = participant name); `processRef` links it to its process.
- `laneSet`/`lane` -> `lane`, parent = its pool; a nested lane takes its enclosing lane as parent.
- Flow nodes -> vocab type. `startEvent`, `endEvent`, `intermediateCatchEvent`/`intermediateThrowEvent`
  are refined by their event definition (message, timer, error, terminate) to the `bpmn_advanced` types;
  `boundaryEvent` stays `boundaryEvent` with parent = `attachedToRef`.
- Parent order for flow nodes: enclosing `subProcess` (deliberate deviation from "lane or pool", so the
  containment of sub-process children is kept), then attached activity, then innermost lane, then pool.
- `dataObjectReference` -> `dataObject`, `dataStoreReference` -> `dataStore` (label from the reference,
  falling back to the referenced data object or store name).
- `sequenceFlow` -> `sequenceFlow`, `messageFlow` -> `messageFlow` (label = name, whitespace collapsed).
- Associations (`association`, `dataInputAssociation`, `dataOutputAssociation`) -> `association`, always
  oriented data -> activity. Text annotation endpoints are dropped.
- Node and edge ids are the BPMN element ids. `label_id` and `order` are written as null.
- Unnamed pools, lanes, tasks and data nodes are dropped together with their edges. Unnamed events and
  gateways are kept with an empty label. Duplicate type+label pairs get " (2)", " (3)" ... (warnings
  are printed to stderr).
- Unsupported elements (e.g. `complexGateway`) are dropped with a warning.

## Known limits
- The upstream files are Trisotech and Camunda exports. A process whose lanes are not in a pool
  (A.4.0, second process) gets lanes with parent null, which matches the XML.
- Models with processes outside any pool (B.1.0) keep those processes as parent-less nodes.
- Unnamed intermediate, boundary and message events fail `tools/check_keys.py` (empty label is only
  allowed on a few types); those files were left out instead of relabelling them.
- C.1.0 has two message start events named "Invoice received" in different pools. The second is
  keyed as "Invoice received (2)" per the duplicate rule, and its prompt names it the same way.
