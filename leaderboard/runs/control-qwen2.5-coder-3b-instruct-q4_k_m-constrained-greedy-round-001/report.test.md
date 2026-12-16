# Run `control-qwen2.5-coder-3b-instruct-q4_k_m-constrained-greedy-round-001` (test split)

person control | profile **cpu** | model `qwen2.5-coder-3b-instruct-q4_k_m` | approach: control: GBNF-constrained XML

Scores compare each output with the real reference diagram's XML (0-1; cutoff: lower is better; match = mean of element F1 and relationship F1).

## Overall

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 48 | 0 | 0.542 | 0.229 | 0.179 | 0.000 | 0.029 | 0.007 | 0.405 | 0.089 | 336.5 |

## By language

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 6 | 0 | 0.167 | 0.000 | 0.111 | 0.000 | 0.000 | 0.000 | 0.686 | 0.056 | 172.3 |
| bpmn | 6 | 0 | 0.167 | 0.000 | 0.203 | 0.000 | 0.000 | 0.030 | 0.596 | 0.101 | 223.1 |
| uml | 36 | 0 | 0.667 | 0.306 | 0.186 | 0.000 | 0.037 | 0.000 | 0.304 | 0.093 | 382.8 |

## By source

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate/ea-modelset | 6 | 0 | 0.167 | 0.000 | 0.111 | 0.000 | 0.000 | 0.000 | 0.686 | 0.056 | 172.3 |
| bpmn/camunda-bpmn-for-research | 2 | 0 | 0.500 | 0.000 | 0.265 | 0.000 | 0.000 | 0.019 | 0.869 | 0.132 | 223.4 |
| bpmn/mangler-2023 | 2 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.269 | 0.000 | 334.5 |
| bpmn/pmo | 2 | 0 | 0.000 | 0.000 | 0.343 | 0.000 | - | 0.071 | 0.649 | 0.171 | 111.5 |
| uml/golden-uml-modelset | 6 | 0 | 0.667 | 0.333 | 0.332 | 0.000 | 0.165 | 0.000 | 0.000 | 0.166 | 435.7 |
| uml/uml-in-the-wild | 30 | 0 | 0.667 | 0.300 | 0.157 | 0.000 | 0.007 | 0.000 | 0.327 | 0.079 | 372.3 |

## By lang

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| en | 24 | 0 | 0.542 | 0.167 | 0.233 | 0.000 | 0.047 | 0.007 | 0.380 | 0.117 | 290.5 |
| id | 24 | 0 | 0.542 | 0.292 | 0.125 | 0.000 | 0.009 | 0.008 | 0.429 | 0.062 | 382.5 |
