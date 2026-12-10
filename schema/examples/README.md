# draw.io validator examples

Run: `python3 tools/validate_drawio.py schema/examples/*.drawio` (add `--type <diagram_type>` to check dgType values against vocab.yaml).
Flags: P = parses, X = xsd_valid, L = link_integrity, D = dgtype_ok, C = cutoff.

| File | P | X | L | D | C | Why |
| --- | --- | --- | --- | --- | --- | --- |
| valid_bpmn_basic.drawio (`--type bpmn_basic`) | T | T | T | T | F | start, tasks, exclusive gateway, end, sequence flows |
| valid_uml_class.drawio (`--type uml_class`) | T | T | T | T | F | generalization + associations |
| valid_archimate.drawio (`--type archimate`) | T | T | T | T | F | nested containment (parent), `<object>` wrapper with label attribute |
| invalid_truncated.drawio | F | F | F | F | T | file cut mid-attribute, never closes |
| invalid_wrong_root.drawio | T | F | T | T | F | root element is `svg`, not `mxfile` |
| invalid_compressed.drawio | T | F | T | T | F | base64 diagram text; message says uncompressed required |
| invalid_dangling_target.drawio | T | T | F | T | F | edge e3 targets missing id `n99` |
| invalid_missing_dgtype.drawio | T | T | T | F | F | cell n2 has no dgType |
| invalid_unknown_element.drawio | T | F | T | T | F | `<mxShape>` is not allowed in root |
| invalid_bad_number.drawio | T | F | T | T | F | mxGeometry x="abc" |
| invalid_bad_flag.drawio | T | F | (F) | T | F | vertex="yes" (L is false only as a side effect: n2 no longer counts as a vertex) |
| invalid_cell_without_id.drawio | T | F | (F) | T | F | mxCell without id (L side effect as above) |
| invalid_placeholder.drawio | T | T | T | T | T | label "Collect payment ... rest omitted" |
