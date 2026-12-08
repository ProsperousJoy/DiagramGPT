# Run `control-qwen2.5-coder-3b-instruct-q4_k_m-plain-greedy` (dev split)

person control | profile **gpu** | model `qwen2.5-coder-3b-instruct-q4_k_m` | approach: control: plain prompt | layout: model-layout | temp 0.0 seed 0

Metrics are means over prompts (0-1, layout 0-100). Cutoff: lower is better.

## Overall

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 40 | 0 | 0.225 | 0.200 | 0.725 | 0.088 | 0.041 | 0.025 | 4.1 | 199.5 |

## By lang

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| en | 20 | 0 | 0.200 | 0.250 | 0.700 | 0.085 | 0.019 | 0.050 | 8.1 | 194.4 |
| id | 20 | 0 | 0.250 | 0.150 | 0.750 | 0.092 | 0.064 | 0.000 | 0.0 | 204.7 |

## By diagram type

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 4 | 0 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | 269.4 |
| bpmn_advanced | 4 | 0 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | 269.7 |
| bpmn_basic | 6 | 0 | 0.000 | 0.333 | 0.667 | 0.000 | 0.000 | 0.000 | 0.0 | 188.3 |
| uml_activity | 4 | 0 | 0.250 | 0.250 | 0.750 | 0.222 | 0.000 | 0.000 | 17.9 | 194.8 |
| uml_class | 6 | 0 | 0.333 | 0.000 | 0.667 | 0.000 | 0.000 | 0.000 | 0.0 | 188.1 |
| uml_component | 4 | 0 | 0.500 | 0.250 | 0.500 | 0.204 | 0.096 | 0.000 | 22.7 | 141.6 |
| uml_sequence | 4 | 0 | 0.250 | 0.250 | 0.750 | 0.050 | 0.000 | 0.000 | 0.0 | 205.0 |
| uml_state | 4 | 0 | 0.750 | 0.750 | 0.250 | 0.408 | 0.318 | 0.250 | 0.0 | 80.6 |
| uml_usecase | 4 | 0 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | 269.7 |

## By source

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| dev | 40 | 0 | 0.225 | 0.200 | 0.725 | 0.088 | 0.041 | 0.025 | 4.1 | 199.5 |

## By difficulty

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| L | 4 | 0 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 | 0.000 | 0.0 | 269.7 |
| M | 24 | 0 | 0.208 | 0.083 | 0.792 | 0.071 | 0.016 | 0.000 | 6.8 | 213.7 |
| S | 12 | 0 | 0.333 | 0.500 | 0.500 | 0.153 | 0.106 | 0.083 | 0.0 | 147.7 |
