# Run `control-qwen2.5-coder-3b-instruct-q4_k_m-plain-greedy-round-001` (test split)

person control | profile **cpu** | model `qwen2.5-coder-3b-instruct-q4_k_m` | approach: control: plain prompt

Scores compare each output with the real reference diagram's XML (0-1; cutoff: lower is better; match = mean of element F1 and relationship F1).

## Overall

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 48 | 0 | 0.479 | 0.271 | 0.169 | 0.009 | 0.040 | 0.011 | 0.300 | 0.089 | 319.6 |

## By language

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 6 | 0 | 0.167 | 0.167 | 0.113 | 0.000 | 0.000 | 0.000 | 0.523 | 0.057 | 302.2 |
| bpmn | 6 | 0 | 0.333 | 0.000 | 0.220 | 0.071 | 0.000 | 0.054 | 0.609 | 0.146 | 169.6 |
| uml | 36 | 0 | 0.556 | 0.333 | 0.170 | 0.000 | 0.051 | 0.000 | 0.186 | 0.085 | 347.5 |

## By source

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate/ea-modelset | 6 | 0 | 0.167 | 0.167 | 0.113 | 0.000 | 0.000 | 0.000 | 0.523 | 0.057 | 302.2 |
| bpmn/camunda-bpmn-for-research | 2 | 0 | 0.500 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.500 | 0.000 | 240.1 |
| bpmn/mangler-2023 | 2 | 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.348 | 0.000 | 180.4 |
| bpmn/pmo | 2 | 0 | 0.500 | 0.000 | 0.659 | 0.214 | - | 0.161 | 0.980 | 0.437 | 88.2 |
| uml/golden-uml-modelset | 6 | 0 | 0.500 | 0.167 | 0.278 | 0.000 | 0.242 | 0.000 | 0.125 | 0.139 | 228.4 |
| uml/uml-in-the-wild | 30 | 0 | 0.567 | 0.367 | 0.149 | 0.000 | 0.006 | 0.000 | 0.196 | 0.074 | 371.3 |

## By lang

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| en | 24 | 0 | 0.458 | 0.208 | 0.222 | 0.018 | 0.043 | 0.017 | 0.274 | 0.120 | 289.8 |
| id | 24 | 0 | 0.500 | 0.333 | 0.117 | 0.000 | 0.035 | 0.007 | 0.329 | 0.059 | 349.3 |
