# Run `control-gemma-4-12b-it-qat-q4_0-plain-greedy-round-001` (test split)

person control | profile **cpu** | model `gemma-4-12b-it-qat-q4_0` | approach: control: plain prompt

Scores compare each output with the real reference diagram's XML (0-1; cutoff: lower is better; match = mean of element F1 and relationship F1).

## Overall

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| all | 48 | 0 | 0.750 | 0.042 | 0.359 | 0.004 | 0.049 | 0.039 | 0.470 | 0.181 | 700.4 |

## By language

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate | 6 | 0 | 0.833 | 0.000 | 0.316 | 0.024 | 0.000 | 0.012 | 0.845 | 0.170 | 874.0 |
| bpmn | 6 | 0 | 0.167 | 0.000 | 0.304 | 0.008 | 0.000 | 0.104 | 0.537 | 0.156 | 1244.0 |
| uml | 36 | 0 | 0.833 | 0.056 | 0.375 | 0.000 | 0.065 | 0.000 | 0.376 | 0.188 | 580.9 |

## By source

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| archimate/ea-modelset | 6 | 0 | 0.833 | 0.000 | 0.316 | 0.024 | 0.000 | 0.012 | 0.845 | 0.170 | 874.0 |
| bpmn/camunda-bpmn-for-research | 2 | 0 | 0.000 | 0.000 | 0.147 | 0.000 | 0.000 | 0.009 | 0.331 | 0.073 | 1269.0 |
| bpmn/mangler-2023 | 2 | 0 | 0.500 | 0.000 | 0.128 | 0.023 | 0.000 | 0.000 | 0.500 | 0.076 | 1869.8 |
| bpmn/pmo | 2 | 0 | 0.000 | 0.000 | 0.636 | 0.000 | - | 0.304 | 0.779 | 0.318 | 593.2 |
| uml/golden-uml-modelset | 6 | 0 | 1.000 | 0.000 | 0.569 | 0.000 | 0.324 | - | 0.440 | 0.285 | 780.5 |
| uml/uml-in-the-wild | 30 | 0 | 0.800 | 0.067 | 0.336 | 0.000 | 0.000 | 0.000 | 0.358 | 0.168 | 540.9 |

## By lang

| group | n | failed | valid | cutoff | element_f1 | relation_f1 | nesting_f1 | layout_match | syntax | match | sec |
|---|---|---|---|---|---|---|---|---|---|---|---|
| en | 24 | 0 | 0.708 | 0.083 | 0.363 | 0.004 | 0.058 | 0.036 | 0.481 | 0.183 | 808.5 |
| id | 24 | 0 | 0.792 | 0.000 | 0.355 | 0.004 | 0.040 | 0.043 | 0.460 | 0.179 | 592.3 |
