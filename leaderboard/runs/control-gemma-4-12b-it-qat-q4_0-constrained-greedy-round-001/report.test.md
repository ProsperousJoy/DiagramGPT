# Run `control-gemma-4-12b-it-qat-q4_0-constrained-greedy-round-001` (test split)

person control | profile **cpu** | model `gemma-4-12b-it-qat-q4_0` | approach: control: GBNF-constrained XML

Scores compare each output with the real reference diagram's XML (0-1; cutoff: lower is better; match = mean of element F1 and relationship F1).

## Overall

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 48 | 0 | 0.562 | 0.188 | 0.250 | 0.023 | 0.034 | 0.028 | 0.432 | 0.137 | 957.5 |

## By language

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 6 | 0 | 0.833 | 0.000 | 0.316 | 0.024 | 0.000 | 0.006 | 0.859 | 0.170 | 940.9 |
| bpmn | 6 | 0 | 0.000 | 0.000 | 0.410 | 0.164 | 0.000 | 0.117 | 0.761 | 0.287 | 964.6 |
| uml | 36 | 0 | 0.611 | 0.250 | 0.213 | 0.000 | 0.044 | 0.000 | 0.286 | 0.106 | 959.0 |

## By source

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate/ea-modelset | 6 | 0 | 0.833 | 0.000 | 0.316 | 0.024 | 0.000 | 0.006 | 0.859 | 0.170 | 940.9 |
| bpmn/camunda-bpmn-for-research | 2 | 0 | 0.000 | 0.000 | 0.465 | 0.135 | 0.000 | 0.048 | 0.938 | 0.300 | 1365.2 |
| bpmn/mangler-2023 | 2 | 0 | 0.000 | 0.000 | 0.114 | 0.025 | 0.000 | 0.000 | 0.443 | 0.070 | 1013.2 |
| bpmn/pmo | 2 | 0 | 0.000 | 0.000 | 0.650 | 0.330 | - | 0.304 | 0.901 | 0.490 | 515.5 |
| uml/golden-uml-modelset | 6 | 0 | 0.667 | 0.000 | 0.431 | 0.000 | 0.235 | 0.000 | 0.315 | 0.216 | 836.4 |
| uml/uml-in-the-wild | 30 | 0 | 0.600 | 0.300 | 0.169 | 0.000 | 0.000 | 0.000 | 0.279 | 0.084 | 983.6 |

## By lang

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| en | 24 | 0 | 0.500 | 0.167 | 0.259 | 0.027 | 0.038 | 0.011 | 0.443 | 0.143 | 1005.2 |
| id | 24 | 0 | 0.625 | 0.208 | 0.241 | 0.020 | 0.031 | 0.049 | 0.422 | 0.130 | 909.7 |
