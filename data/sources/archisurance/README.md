# ArchiSurance (ArchiMate) source

## Source and license

- Case study: "ArchiSurance Case Study", The Open Group, licensed under CC BY-SA 3.0.
  Attribution: The Open Group, ArchiSurance Case Study (Version 2 and later, by Henk Jonkers, Iver Band, Dick Quartel and Marc Lankhorst).
- Official pages: https://case-studies.opengroup.org/archisurance-case-study/latest/01-doc/executive-summary.html and the browsable model at https://pubs.opengroup.org/architecture/case-study-models/archisurance-html/id-1af2944d-77b2-4f6a-b0ec-06cf89d9043e/elements/model.html . Both redirect to an SSO login (identity.opengroup.org) when fetched without a session, so they could not be read directly.
- Model data used: the ArchiMate 2.1 Model Exchange File "Archisurance Example" (Open Group exchange format, 17 views, 120 elements, 176 relationships), taken from the public GitHub repository borkdominik/CM2KG, path `ArchiModels-master/Archisurance/Archisurance.xml`, commit 961d32b33b2d7f05a6674ec2e5e5947ef79d6db0. The file is not the Open Group's own download; it is a third-party copy. Check it against the official model before relying on exact labels.
- Background facts for the prompts (three merged insurers: Home & Away, PRO-FIT, Legally Yours) were taken from a public PDF copy of the case study: https://insatunisia.github.io/TP-Urbanisation/files/ArchiSurance_case_study.pdf . Not checked against the official site.

## Scripts

- `convert.py MODEL.xml --list` lists views with element and relationship counts.
- `convert.py MODEL.xml VIEW_ID OUT_KEY.json` writes one key.json (`diagram_type` archimate).
  - Every element drawn in the view becomes a node; the type is mapped from the 2.1 name to `schema/vocab.yaml` (e.g. `InfrastructureService` -> `TechnologyService`, `Network` -> `CommunicationNetwork`).
  - `parent` is the nearest enclosing model element drawn in the view. Diagram-only group boxes (nodes without an element reference) are not model elements, so they are skipped and their children get `parent: null`.
  - Every connection that references a relationship becomes an edge, with source and target as in the model. `UsedByRelationship` maps to `Serving` (source is the served service, target is the user). Other mappings are by name (Realisation -> Realization, Specialisation -> Specialization, and so on).
  - Ids are the exchange-file identifiers. Labels have inner whitespace collapsed. Duplicate type+label pairs get " (2)", " (3)" appended.
  - The 2.1 file types some items named "... Goal" as `Principle`; the key keeps the model's type.
- `build_tasks.py MODEL.xml` writes the 12 task folders `data/tasks/archisurance-archimate-*` (task.json, key.json, prompt.en.md) with a shared background paragraph and a view-specific topic sentence. Prompts name every node label verbatim in double quotes, give each element's kind in plain words, and describe every relationship in plain words.

## Views used (exchange-format view id, element count)

| Task | View | Nodes | Edges |
| --- | --- | --- | --- |
| archisurance-archimate-layered | Layered View (id-4056) | 30 | 28 |
| archisurance-archimate-business_process | Business Process View (id-3761) | 20 | 25 |
| archisurance-archimate-business_cooperation | Business Cooperation View (id-4224) | 17 | 17 |
| archisurance-archimate-actor_cooperation | Actor Cooperation view (id-4165) | 21 | 26 |
| archisurance-archimate-business_function | Business Function View (id-3722) | 10 | 19 |
| archisurance-archimate-organisation_tree | Organisation Tree View (id-3965) | 13 | 12 |
| archisurance-archimate-application_cooperation | Application Cooperation View (id-4279) | 9 | 9 |
| archisurance-archimate-application_behaviour | Application Behaviour View (id-3865) | 10 | 7 |
| archisurance-archimate-information_structure | Information Structure View (id-3821) | 15 | 20 |
| archisurance-archimate-infrastructure | Technical Infrastructure View (id-3893) | 17 | 9 |
| archisurance-archimate-implementation | Implementation and Installation View (id-4318) | 11 | 9 |
| archisurance-archimate-motivation | Goal and Principle View (id-16fe3cf9) | 9 | 0 |

Views left out: the empty "Archimate View" (id-3641, 0 elements), and the other views (Application Structure, Service Realisation, Organisation Structure, Business Product), which were not needed for coverage.

## Caveats

- Task `origin` fields point to the model page URL above plus the view name and exchange id. The per-view page URLs could not be read because the site requires login.
- The Motivation view has no relationships, so its key has no edges.
- Prompt Indonesian versions (`prompt.id.md`, `label_id`) are not written yet.
