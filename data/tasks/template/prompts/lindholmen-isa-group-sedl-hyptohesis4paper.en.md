Draw the following UML diagram in UML XMI. It has 8 elements and 7 relationships.
Title: Hyptohesis4Paper

Elements:
E1. Class "Hypothesis"
E2. Class "DescriptiveHypothesis"
E3. Class "RelationalHypothesis"
E4. Class "AssociationalHypothesis"
E5. Class "DifferentialHypothesis"
E6. Class "Outcome"
E7. Class "Factor"
E8. Class "Assertion"

Relationships:
R1. Generalization from E4 to E3
R2. Generalization from E2 to E1
R3. Generalization from E3 to E1
R4. Generalization from E5 to E3
R5. Association from E1 to E6 "hypothesis_dependentVariable_1"
R6. Association from E3 to E7 "relationalHypothesis_independentVariable_1"
R7. Association with aggregation=composite from E2 to E8 "descriptiveHypothesis_assertion_1"
