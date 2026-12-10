# PET (Process Extraction from Text) source

- Dataset: Bellan et al. 2022, "PET: a new dataset for process extraction from text",
  https://huggingface.co/datasets/patriziobellan/PET (test split, 45 documents, expert BPMN annotations).
- License: MIT (dataset card front matter; the card's "Licensing Information" section is empty).
- Converter: `convert_pet.py` (`--parquet <test.parquet> --doc <doc-N.M> --task-id <id> --out-dir <dir>`)
  writes key.json, task.json and prompt.en.md. The text is rebuilt from the space-tokenised words.
- Mapping: Activity -> task (label = activity words + "uses" Activity Data); XOR/AND gateways ->
  exclusiveGateway/parallelGateway (merged via "same gateway"); flow -> sequenceFlow; a Condition
  Specification between a gateway and its target becomes the edge label; Actor/Further Specification
  are not nodes. Two or more distinct performers -> bpmn_advanced with pool "Process" and one lane per
  performer. Tasks without a performer, gateways, and start/end events take the lane of a flow neighbour
  (predecessor first), so no flow crosses pools. Gateways with one incoming and one outgoing flow are
  removed and their flow spliced. Start/end events are added for unconnected nodes.
- Used documents (20, tasks pet-bpmn-01..20): doc-10.13, 8.3, 10.1, 10.5, 3.2, 6.2, 8.1 (S);
  doc-10.12, 3.6, 9.2, 9.1, 3.8, 1.4, 10.3, 1.1 (M); doc-3.5, 6.4, 6.1, 2.2, 4.1 (L).
- Known limits: duplicate gateway labels are suffixed " (2)"; the original Friedrich et al. texts are
  not in the dataset, so spacing and quotes may differ slightly from the source.
