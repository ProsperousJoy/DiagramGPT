# Run `control-qwen2.5-coder-3b-instruct-q4_k_m-json-greedy` (dev split)

person control | profile **gpu** | model `qwen2.5-coder-3b-instruct-q4_k_m` | approach: control: JSON + auto-layout | layout: tool-layout | temp 0.0 seed 0

Metrics are means over prompts (0-1, layout 0-100). Cutoff: lower is better.

## Overall

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| all | 40 | 0 | 1.000 | 1.000 | 0.025 | 0.733 | 0.431 | 0.975 | 86.4 | 33.4 |

## By lang

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| en | 20 | 0 | 1.000 | 1.000 | 0.000 | 0.863 | 0.534 | 1.000 | 88.0 | 28.5 |
| id | 20 | 0 | 1.000 | 1.000 | 0.050 | 0.603 | 0.329 | 0.950 | 84.8 | 38.4 |

## By diagram type

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 4 | 0 | 1.000 | 1.000 | 0.250 | 0.561 | 0.128 | 0.750 | 62.9 | 91.0 |
| bpmn_advanced | 4 | 0 | 1.000 | 1.000 | 0.000 | 0.559 | 0.255 | 1.000 | 82.5 | 56.9 |
| bpmn_basic | 6 | 0 | 1.000 | 1.000 | 0.000 | 0.930 | 0.673 | 1.000 | 86.3 | 22.1 |
| uml_activity | 4 | 0 | 1.000 | 1.000 | 0.000 | 0.816 | 0.461 | 1.000 | 82.5 | 32.5 |
| uml_class | 6 | 0 | 1.000 | 1.000 | 0.000 | 0.885 | 0.708 | 1.000 | 88.0 | 27.2 |
| uml_component | 4 | 0 | 1.000 | 1.000 | 0.000 | 0.730 | 0.420 | 1.000 | 92.0 | 16.8 |
| uml_sequence | 4 | 0 | 1.000 | 1.000 | 0.000 | 0.512 | 0.250 | 1.000 | 97.5 | 18.6 |
| uml_state | 4 | 0 | 1.000 | 1.000 | 0.000 | 0.829 | 0.545 | 1.000 | 90.1 | 16.5 |
| uml_usecase | 4 | 0 | 1.000 | 1.000 | 0.000 | 0.602 | 0.184 | 1.000 | 95.0 | 28.2 |

## By source

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| dev | 40 | 0 | 1.000 | 1.000 | 0.025 | 0.733 | 0.431 | 0.975 | 86.4 | 33.4 |

## By difficulty

| group | n | failed | valid | link_integrity | cutoff | node_f1 | edge_f1 | render | layout | sec |
|---|---|---|---|---|---|---|---|---|---|---|
| L | 4 | 0 | 1.000 | 1.000 | 0.250 | 0.432 | 0.143 | 0.750 | 63.8 | 111.3 |
| M | 24 | 0 | 1.000 | 1.000 | 0.000 | 0.773 | 0.458 | 1.000 | 88.0 | 27.8 |
| S | 12 | 0 | 1.000 | 1.000 | 0.000 | 0.753 | 0.474 | 1.000 | 90.9 | 18.7 |
