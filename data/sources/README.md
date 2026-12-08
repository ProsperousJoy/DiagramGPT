# Real diagram sources

Every diagram here is a real diagram made by a person or an organisation, in its original file format. Each source folder has:

- `README.md` — where it comes from (link, version or commit, date), what it contains (counted from the files), its licence
- `files/` — the original files, unchanged (only Visio binaries were left out where noted)

| Language | Source | Diagrams | Format | Licence |
|---|---|---|---|---|
| BPMN | [miwg](bpmn/miwg) — OMG BPMN MIWG reference models | 22 (+5 WIP) | BPMN 2.0 XML + DI | CC BY 3.0 |
| BPMN | [omg-bpmn-by-example](bpmn/omg-bpmn-by-example) — figures of the OMG document "BPMN 2.0 by Example" | 25 (24 with DI) | BPMN 2.0 XML + DI | restricted (OMG) |
| BPMN | [mangler-2023](bpmn/mangler-2023) — 24 text descriptions, 223 models scored 0-5 by an expert | 223 | BPMN 2.0 XML + DI | CC BY 4.0 |
| BPMN | [camunda-bpmn-for-research](bpmn/camunda-bpmn-for-research) — 4 exercises (EN, DE): text, model solution, participants' diagrams | 10 solutions + 3,729 | BPMN 2.0 XML + DI | "research purposes" |
| BPMN | [pmmc-2015](bpmn/pmmc-2015) — university admission processes | 9 | BPMN 2.0 XML + DI | not stated |
| BPMN | [pmo](bpmn/pmo) — 55 descriptions + models (edited copies, see README) | 55 | several | CC BY 4.0 |
| ArchiMate | [opengroup](archimate/opengroup) — ArchiSurance 3.1, ArchiMetal 3.1, banking case, BIAN, information architecture | 227 views | Open Group exchange XML | Open Group (see README) |
| ArchiMate | [archimodels](archimate/archimodels) — ArchiSurance 2.1, ArchiMetal 2.1, Open Day | 99 views | exchange XML + Archi | no licence file |
| ArchiMate | [gemma](archimate/gemma) — Dutch municipalities' reference architecture | 248 views | exchange XML | EUPL |
| ArchiMate | [eira](archimate/eira) — EU interoperability reference architecture v4, v5, v6 | 14 views each | exchange XML / Archi | ISA Product License |
| ArchiMate | [sara-sabr-ea-models](archimate/sara-sabr-ea-models) — Government of Canada EA models (+ Open Group aviation RA) | 12 models | Archi | CC0 (aviation RA restricted) |
| ArchiMate | [ea-modelset](archimate/ea-modelset) — 976 of the 977 models collected by TU Wien (one left out: leaked token) | about 7,150 views | exchange XML | per model |
| UML | [pssm](uml/pssm) — test suite of the OMG PSSM specification | 215 (113 state machine, 93 activity, 9 class) | Papyrus (.uml XMI + .notation) | EPL 2.0 |
| UML | [papyrus-uml-diagrams-org-examples](uml/papyrus-uml-diagrams-org-examples) — uml-diagrams.org examples in Papyrus | 8 | Papyrus | EPL 2.0 |
| UML | [papyrus-projectmanagement](uml/papyrus-projectmanagement) | 4 class | Papyrus | EPL 1.0 |
| UML | [uml-designer-travelagency](uml/uml-designer-travelagency) | 11 (incl. sequence) | .uml XMI + Sirius .aird | EPL 1.0 |
| UML | [golden-uml-modelset](uml/golden-uml-modelset) — 45 class diagrams with text descriptions | 45 | PlantUML text (not XML) | CC BY 4.0 |
| UML | [lindholmen](uml/lindholmen) — UML files from GitHub projects | 549 Papyrus, 859 XMI (807 Umbrello), 145 Topcased models | Papyrus / Umbrello XMI / Topcased | per project |
| UML | [omg-uml-2.5.1](uml/omg-uml-2.5.1) — the UML metamodel and its OCL constraints (no diagrams) | — | XMI | OMG |

The specification PDFs (BPMN, UML, ArchiMate, TOGAF) and Larman are **not** here: their diagrams exist only as pictures, and
`books/README.md` explains how to get them.

## Rights holders

Some files are copyrighted and their terms do not allow redistribution (marked "restricted" in the source READMEs). They are
here for non-commercial research use. If you hold rights to any file and want it removed, open an issue in this repository
and we will take it down.
