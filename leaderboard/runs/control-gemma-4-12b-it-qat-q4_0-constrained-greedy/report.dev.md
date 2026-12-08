# Run `control-gemma-4-12b-it-qat-q4_0-constrained-greedy` (dev split)

person control | profile **cpu** | model `gemma-4-12b-it-qat-q4_0` | approach: control: GBNF-constrained XML | layout: model-layout | temp 0.0 seed 0

Metrics are means over prompts (0-1, layout 0-100). Cutoff: lower is better.

## Overall

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 40 | 29 | 0.125 | 0.125 | 0.875 | 0.118 | 0.123 | 0.125 | 11.5 | 1085.7 |

## By lang

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| en | 20 | 15 | 0.100 | 0.100 | 0.900 | 0.096 | 0.100 | 0.100 | 9.0 | 1166.4 |
| id | 20 | 14 | 0.150 | 0.150 | 0.850 | 0.140 | 0.145 | 0.150 | 13.9 | 1018.5 |

## By diagram type

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 4 | 2 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | 1678.3 |
| bpmn_advanced | 4 | 4 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | - |
| bpmn_basic | 6 | 6 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | - |
| uml_activity | 4 | 4 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | - |
| uml_class | 6 | 4 | 0.333 | 0.333 | 0.667 | 0.333 | 0.333 | 0.333 | 30.9 | 448.0 |
| uml_component | 4 | 2 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | 1667.9 |
| uml_sequence | 4 | 1 | 0.750 | 0.750 | 0.250 | 0.677 | 0.727 | 0.750 | 68.3 | 254.0 |
| uml_state | 4 | 2 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | 1796.2 |
| uml_usecase | 4 | 4 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | - |

## By source

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| dev | 40 | 29 | 0.125 | 0.125 | 0.875 | 0.118 | 0.123 | 0.125 | 11.5 | 1085.7 |

## By difficulty

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| L | 4 | 4 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | - |
| M | 24 | 18 | 0.083 | 0.083 | 0.917 | 0.083 | 0.083 | 0.083 | 7.7 | 1264.7 |
| S | 12 | 7 | 0.250 | 0.250 | 0.750 | 0.226 | 0.242 | 0.250 | 22.8 | 870.9 |
