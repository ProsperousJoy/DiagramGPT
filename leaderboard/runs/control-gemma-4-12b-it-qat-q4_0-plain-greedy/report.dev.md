# Run `control-gemma-4-12b-it-qat-q4_0-plain-greedy` (dev split)

person control | profile **cpu** | model `gemma-4-12b-it-qat-q4_0` | approach: control: plain prompt | layout: model-layout | temp 0.0 seed 0

Metrics are means over prompts (0-1, layout 0-100). Cutoff: lower is better.

## Overall

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 40 | 3 | 0.500 | 0.500 | 0.325 | 0.004 | 0.000 | 0.525 | 47.8 | 785.5 |

## By lang

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| en | 20 | 2 | 0.500 | 0.450 | 0.350 | 0.008 | 0.000 | 0.500 | 44.8 | 699.1 |
| id | 20 | 1 | 0.500 | 0.550 | 0.300 | 0.000 | 0.000 | 0.550 | 50.8 | 867.3 |

## By diagram type

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 4 | 2 | 0.250 | 0.250 | 0.500 | 0.000 | 0.000 | 0.250 | 22.4 | 850.3 |
| bpmn_advanced | 4 | 1 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | 1529.3 |
| bpmn_basic | 6 | 0 | 0.333 | 0.333 | 0.500 | 0.000 | 0.000 | 0.333 | 32.9 | 516.3 |
| uml_activity | 4 | 0 | 0.250 | 0.250 | 0.250 | 0.000 | 0.000 | 0.250 | 24.1 | 980.7 |
| uml_class | 6 | 0 | 0.500 | 0.667 | 0.167 | 0.028 | 0.000 | 0.667 | 62.1 | 928.9 |
| uml_component | 4 | 0 | 1.000 | 0.750 | 0.000 | 0.000 | 0.000 | 1.000 | 88.5 | 650.3 |
| uml_sequence | 4 | 0 | 0.750 | 0.750 | 0.250 | 0.000 | 0.000 | 0.750 | 67.4 | 763.4 |
| uml_state | 4 | 0 | 0.750 | 0.750 | 0.000 | 0.000 | 0.000 | 0.750 | 72.1 | 375.3 |
| uml_usecase | 4 | 0 | 0.750 | 0.750 | 0.250 | 0.000 | 0.000 | 0.750 | 61.0 | 756.1 |

## By source

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| dev | 40 | 3 | 0.500 | 0.500 | 0.325 | 0.004 | 0.000 | 0.525 | 47.8 | 785.5 |

## By difficulty

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| L | 4 | 3 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | 1637.9 |
| M | 24 | 0 | 0.500 | 0.500 | 0.250 | 0.007 | 0.000 | 0.542 | 48.2 | 869.6 |
| S | 12 | 0 | 0.667 | 0.667 | 0.250 | 0.000 | 0.000 | 0.667 | 63.0 | 546.2 |
