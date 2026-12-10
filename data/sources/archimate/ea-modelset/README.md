# EA ModelSet (TU Wien)

- Upstream: https://github.com/me-big-tuwien-ac-at/EAModelSet at commit 4ebe30540dc85d4a048125ef0cc5e26d827ba202 (2024-08-06), dataset v0.0.3
- `files/dataset/dataset.json`: metadata for each model (source, repository, licence, language, counts)
- `files/dataset/processed-models/<id>/model.xml`: 976 of the 977 models as Open Group exchange files (973 in the ArchiMate 3 format,
  972 with view geometry; 7,150 views in total). Only `model.xml` is included; the dataset's `.archimate`, `.json` and `.csv`
  copies of the same models are not.
- `files/raw-data/other/`: EARTh, WFL and community models from the dataset's raw data (its Open Group and EIRA files are in
  `../opengroup/` and `../eira/`)
- Licence: per model, see `license` in `dataset.json`: about 150 models carry an open licence (MIT, Apache 2.0, GPL, CC0, CC-BY,
  EPL, WTFPL); the rest are empty, "Not found", "Unspecified" or "Other". No licence file for the dataset itself.
- Left out: `processed-models/490512c1-d52a-4558-8ecc-326bcf3cea69/model.xml` — it contains a leaked Slack API token
  (found by GitHub push protection); the model is still in the upstream repository.
