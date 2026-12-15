# Run `control-qwen2.5-coder-3b-instruct-q4_k_m-json-greedy-round-001` (test split)

person control | profile **cpu** | model `qwen2.5-coder-3b-instruct-q4_k_m` | approach: control: JSON + auto-layout

Scores compare each output with the real reference diagram's XML (0-1; cutoff: lower is better; match = mean of element F1 and relationship F1).

## Overall

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 48 | 0 | 0.875 | 0.125 | 0.185 | 0.002 | 0.000 | 0.014 | 0.870 | 0.094 | 166.0 |

## By language

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 6 | 0 | 0.833 | 0.167 | 0.028 | 0.000 | 0.000 | 0.000 | 0.833 | 0.014 | 236.9 |
| bpmn | 6 | 0 | 0.667 | 0.333 | 0.168 | 0.000 | 0.000 | 0.036 | 0.661 | 0.084 | 280.2 |
| uml | 36 | 0 | 0.917 | 0.083 | 0.214 | 0.002 | 0.000 | 0.000 | 0.911 | 0.108 | 135.1 |

## By source

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate/ea-modelset | 6 | 0 | 0.833 | 0.167 | 0.028 | 0.000 | 0.000 | 0.000 | 0.833 | 0.014 | 236.9 |
| bpmn/camunda-bpmn-for-research | 2 | 0 | 0.500 | 0.500 | 0.056 | 0.000 | 0.000 | 0.000 | 0.482 | 0.028 | 325.0 |
| bpmn/mangler-2023 | 2 | 0 | 0.500 | 0.500 | 0.049 | 0.000 | 0.000 | 0.000 | 0.500 | 0.024 | 447.1 |
| bpmn/pmo | 2 | 0 | 1.000 | 0.000 | 0.400 | 0.000 | - | 0.107 | 1.000 | 0.200 | 68.6 |
| uml/golden-uml-modelset | 6 | 0 | 0.833 | 0.167 | 0.317 | 0.014 | 0.000 | 0.000 | 0.808 | 0.165 | 224.7 |
| uml/uml-in-the-wild | 30 | 0 | 0.933 | 0.067 | 0.194 | 0.000 | 0.000 | 0.000 | 0.932 | 0.097 | 117.1 |

## By lang

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| en | 24 | 0 | 0.917 | 0.083 | 0.216 | 0.004 | 0.000 | 0.015 | 0.907 | 0.110 | 128.2 |
| id | 24 | 0 | 0.833 | 0.167 | 0.155 | 0.000 | 0.000 | 0.013 | 0.833 | 0.077 | 203.7 |
