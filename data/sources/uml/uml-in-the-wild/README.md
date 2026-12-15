# UML-in-the-Wild: selected diagrams with their own documentation

- Dataset: UML-in-the-Wild (Zenodo 10.5281/zenodo.20537143, CC BY 4.0 for the dataset's own contributions), 143,427
  PlantUML files mined from open-source repositories through World of Code (snapshot of May 2023).
- Only the diagrams listed in `selection.json` are copied here (`files/<kind>-<blob>.puml`, unchanged), each with the
  documentation section of its own repository that describes it (`files/<kind>-<blob>.text.md`), fetched on the date
  in `selection.json`. The selection rule is written in `selection.json`; every entry records the repository, the
  path of the diagram, the documentation file and why it was selected.
- Licences: each file stays under its repository's licence, recorded per entry. Several repositories have no licence
  file. They are included for research use; any of them will be removed on request.
- The search that found them (all 48,307 use case / sequence / activity / component / deployment diagrams of the
  dataset with a known repository, looking for documentation that mentions the diagram file) is not part of the
  benchmark; it ran on 2026-12-16.
