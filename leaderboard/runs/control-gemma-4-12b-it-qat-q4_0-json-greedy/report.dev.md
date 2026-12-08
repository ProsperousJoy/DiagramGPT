# Run `control-gemma-4-12b-it-qat-q4_0-json-greedy` (dev split)

person control | profile **cpu** | model `gemma-4-12b-it-qat-q4_0` | approach: control: JSON + auto-layout | layout: tool-layout | temp 0.0 seed 0

Metrics are means over prompts (0-1, layout 0-100). Cutoff: lower is better.

## Overall

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 40 | 0 | 1.000 | 1.000 | 0.000 | 0.935 | 0.873 | 1.000 | 91.9 | 423.3 |

## By lang

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| en | 20 | 0 | 1.000 | 1.000 | 0.000 | 0.940 | 0.881 | 1.000 | 91.8 | 423.6 |
| id | 20 | 0 | 1.000 | 1.000 | 0.000 | 0.931 | 0.864 | 1.000 | 92.0 | 423.0 |

## By diagram type

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 4 | 0 | 1.000 | 1.000 | 0.000 | 0.990 | 0.917 | 1.000 | 84.5 | 508.8 |
| bpmn_advanced | 4 | 0 | 1.000 | 1.000 | 0.000 | 0.845 | 0.683 | 1.000 | 93.1 | 934.6 |
| bpmn_basic | 6 | 0 | 1.000 | 1.000 | 0.000 | 0.698 | 0.457 | 1.000 | 97.9 | 296.9 |
| uml_activity | 4 | 0 | 1.000 | 1.000 | 0.000 | 0.984 | 0.941 | 1.000 | 97.3 | 478.1 |
| uml_class | 6 | 0 | 1.000 | 1.000 | 0.000 | 0.993 | 1.000 | 1.000 | 88.3 | 425.7 |
| uml_component | 4 | 0 | 1.000 | 1.000 | 0.000 | 1.000 | 1.000 | 1.000 | 86.4 | 432.5 |
| uml_sequence | 4 | 0 | 1.000 | 1.000 | 0.000 | 1.000 | 1.000 | 1.000 | 100.0 | 170.1 |
| uml_state | 4 | 0 | 1.000 | 1.000 | 0.000 | 1.000 | 1.000 | 1.000 | 95.8 | 257.2 |
| uml_usecase | 4 | 0 | 1.000 | 1.000 | 0.000 | 1.000 | 1.000 | 1.000 | 82.8 | 367.8 |

## By source

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| dev | 40 | 0 | 1.000 | 1.000 | 0.000 | 0.935 | 0.873 | 1.000 | 91.9 | 423.3 |

## By difficulty

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| L | 4 | 0 | 1.000 | 1.000 | 0.000 | 0.835 | 0.600 | 1.000 | 83.6 | 831.2 |
| M | 24 | 0 | 1.000 | 1.000 | 0.000 | 0.939 | 0.911 | 1.000 | 90.3 | 447.5 |
| S | 12 | 0 | 1.000 | 1.000 | 0.000 | 0.963 | 0.887 | 1.000 | 97.8 | 238.9 |
