# Third-party sources and licences

Some benchmark tasks are derived from public datasets. Their licences still apply to the derived
prompts and answer keys (`data/tasks/<source>-*`). Details per source: `data/sources/<source>/README.md`.

| Tasks | Source | Licence | Attribution |
| --- | --- | --- | --- |
| `pet-bpmn-*` (20) | PET dataset, Bellan et al. 2022, "PET: a new dataset for process extraction from text", https://huggingface.co/datasets/patriziobellan/PET | MIT | Process texts and BPMN annotations by the PET authors |
| `miwg-bpmn_advanced-*` (10) | OMG BPMN Model Interchange Working Group test suite, https://github.com/bpmn-miwg/bpmn-miwg-test-suite | CC BY 3.0 | Reference models by the BPMN MIWG. Converted to graph keys and described in prompts |
| `archisurance-archimate-*` (11) | ArchiSurance Case Study, The Open Group | CC BY-SA 3.0 | Views of the case study model. **Share-alike:** these tasks are licensed CC BY-SA 3.0 |
| `umlpub-uml_class-sakila-*` | MySQL Sakila sample database, https://dev.mysql.com/doc/sakila/en/ | BSD-style (file header) | Oracle Corporation |
| `umlpub-uml_class-northwind-*` | Northwind (PostgreSQL port), https://github.com/pthom/northwind_psql | Ms-PL | Microsoft sample database |
| `umlpub-uml_class-chinook-*` | Chinook database, https://github.com/lerocha/chinook-database | MIT | Luis Rocha |
| `umlpub-uml_class-hr-*` | Oracle HR sample schema, https://github.com/oracle-samples/db-sample-schemas | MIT-style (UPL grant, LICENSE.txt) | Oracle Corporation |
| `umlpub-uml_class-employees-*` | MySQL employees sample, https://github.com/datacharmer/test_db | CC BY-SA 3.0 | Fusheng Wang, Carlo Zaniolo; Giuseppe Maxia. **Share-alike:** these tasks are licensed CC BY-SA 3.0 |
| `umlpub-uml_class-adventureworks-*` | AdventureWorks OLTP, https://github.com/microsoft/sql-server-samples | MIT | Microsoft Corporation |

Other files:
- `schema/archimate_relationships.json` is derived from the Archi project's `relationships.xml`,
  https://github.com/archimatetool/archi (MIT).
- The draw.io viewer (`viewer-static.min.js`, Apache 2.0, JGraph Ltd) is downloaded at run time, not stored here.
- Specification PDFs (OMG BPMN, OMG UML, ArchiMate, TOGAF) are **not** included; see `books/README.md`.

All other tasks (`fresh-*`, `data/dev/*`), the case studies in `data/cases/`, and the code are original work.
