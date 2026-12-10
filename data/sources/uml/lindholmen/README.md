# UML files from GitHub projects listed in the Lindholmen dataset

- Index: Lindholmen dataset v2.0 (https://se.informatik.uni-rostock.de/forschung/datensaetze-und-tools/mirror-lindholmen-datensatz/),
  `files/index/UMLFiles_List_V2.0.csv` (93,606 links). The index is CC BY-SA 4.0.
- Files downloaded on 2026-12-08 from raw.githubusercontent.com, branch as listed in the index, stored under their original
  path: `files/<kind>/<owner>/<repo>/<path>`
  - `papyrus/`: 549 Papyrus models (`.uml` + `.notation`) from 393 projects. Method: up to 2 `.uml` files sampled per project
    (8,215 checked; 5,964 still existed; 549 had a `.notation` next to them, 5,269 had no diagram file at all).
  - `xmi/`: 859 `.xmi` files with diagram geometry (807 written by Umbrello). Method: 1 `.xmi` sampled per project (1,391 projects,
    1,096 still existed). Tool and geometry detection per file in `files/scan/xmi_scan.json`.
  - `topcased/`: 145 Topcased models (`.uml` + `.umldi`) from 101 projects.
- `files/scan/project_licenses.json`: licence file found at each project's root (1,251 projects): none 900, GPL-2.0 94, GPL-3.0 53,
  MIT 50, BSD 40, LGPL 29, Apache-2.0 28, EPL 23, AGPL-3.0 15, other 16, CC-BY 1, CC0 1, Unlicense 1.
- Licence: each file belongs to its project. Projects without a licence file are all rights reserved by default (**restricted**).
- Quality: these are real people's projects (many student projects, several languages); not checked for correctness.
