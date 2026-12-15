# Third-party material and licences

All reference diagrams are third-party files, kept unchanged in `data/sources/<language>/<source>/files/`. Each source
folder's `README.md` gives the origin (link, version or commit), what it contains and its licence; the overview is
[`data/sources/README.md`](data/sources/README.md). Some files are copyrighted with terms that do not allow
redistribution (marked "restricted" there); they are here for non-commercial research use and will be removed if a
rights holder asks (open an issue).

English prompts in `data/tasks/prompts/` are third-party texts, unchanged after one fixed instruction line: Mangler et
al. 2023 (Zenodo 7783492, CC BY 4.0), Camunda "BPMN for Research" (research use), viadee coherence-checking dataset
(GPL-3.0), PMo dataset (Zenodo 15857589, CC BY 4.0), Golden UML ModelSet (Zenodo 16985873, CC BY 4.0), ArchiMate view
documentation from EA ModelSet models (per model, see its dataset.json), and documentation sections of open-source
repositories (licence per entry in `data/sources/uml/uml-in-the-wild/selection.json`). Indonesian prompts are
translations of these texts made by Claude (AI).

Schemas and rule tables in `schema/` come from the OMG, The Open Group, DCMI, W3C and the Archi project (MIT); see
[`schema/README.md`](schema/README.md).

The UML rules are read from the OMG's `UML.xmi` (UML 2.5.1), in `data/sources/uml/omg-uml-2.5.1/`.

Specification PDFs (OMG BPMN, OMG UML, ArchiMate, TOGAF) and Larman are **not** included; see `books/README.md`.

The code in `tools/` and `baselines/` is original work.
