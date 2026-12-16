# Run `control-gemma-4-12b-it-qat-q4_0-json-greedy-round-001` (test split)

person control | profile **cpu** | model `gemma-4-12b-it-qat-q4_0` | approach: control: JSON + auto-layout

Scores compare each output with the real reference diagram's XML (0-1; cutoff: lower is better; match = mean of element F1 and relationship F1).

## Overall

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 48 | 0 | 1.000 | 0.000 | 0.435 | 0.167 | 0.039 | 0.025 | 0.984 | 0.301 | 374.2 |

## By language

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 6 | 0 | 1.000 | 0.000 | 0.253 | 0.000 | 0.053 | 0.007 | 0.882 | 0.127 | 695.8 |
| bpmn | 6 | 0 | 1.000 | 0.000 | 0.361 | 0.091 | 0.000 | 0.043 | 0.998 | 0.226 | 418.7 |
| uml | 36 | 0 | 1.000 | 0.000 | 0.477 | 0.208 | 0.043 | - | 1.000 | 0.343 | 313.2 |

## By source

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate/ea-modelset | 6 | 0 | 1.000 | 0.000 | 0.253 | 0.000 | 0.053 | 0.007 | 0.882 | 0.127 | 695.8 |
| bpmn/camunda-bpmn-for-research | 2 | 0 | 1.000 | 0.000 | 0.393 | 0.114 | 0.000 | 0.021 | 0.995 | 0.254 | 478.1 |
| bpmn/mangler-2023 | 2 | 0 | 1.000 | 0.000 | 0.229 | 0.027 | - | 0.000 | 1.000 | 0.128 | 504.3 |
| bpmn/pmo | 2 | 0 | 1.000 | 0.000 | 0.461 | 0.133 | 0.000 | 0.107 | 1.000 | 0.297 | 273.5 |
| uml/golden-uml-modelset | 6 | 0 | 1.000 | 0.000 | 0.573 | 0.338 | 0.142 | - | 1.000 | 0.456 | 527.5 |
| uml/uml-in-the-wild | 30 | 0 | 1.000 | 0.000 | 0.458 | 0.182 | 0.000 | - | 1.000 | 0.320 | 270.3 |

## By lang

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| en | 24 | 0 | 1.000 | 0.000 | 0.486 | 0.197 | 0.052 | 0.040 | 0.984 | 0.342 | 395.7 |
| id | 24 | 0 | 1.000 | 0.000 | 0.383 | 0.138 | 0.025 | 0.010 | 0.984 | 0.261 | 352.7 |
