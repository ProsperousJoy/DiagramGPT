# Business Process Coherence Checking Dataset (viadee)

- Upstream: https://github.com/viadee/process-document-coherence-checking-dataset at commit b7bd141e8ed9f8060961b5543c7793b0328fe07f (2025-08-13), copied unchanged into `files/`
- 12 process descriptions (`<Process>/<Process>.txt`) with a BPMN 2.0 model with BPMN DI (`<Process>.bpmn`) each.
  Six pairs come from Friedrich et al. (2011): Dispatching, Hospital, Hotel, Part Production, Recourse, Zoo;
  six from Eid-Sabbagh et al. (2012): Client Acquisition, Credit, Invoice, Purchasing, Replacement Parts, Web Design.
- `*_V2.bpmn` / `*_V3.bpmn` and `solution_config.json` are deliberately changed versions made by viadee for their
  coherence-checking experiment; the benchmark uses only the unchanged model (the file without a version suffix).
- Dispatching and Recourse have the same descriptions as the Camunda "BPMN for Research" exercises (`../camunda-bpmn-for-research`),
  so the benchmark uses the Camunda copies of those two.
- Licence: GNU GPL v3 (`files/LICENSE`)
