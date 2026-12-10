Draw the following UML diagram in UML XMI. It has 13 elements and 12 relationships.
Title: HypothesisClassDiagram

Elements:
E1. Class "Hypothesis"
E2. Class "DescriptiveHypothesis"
E3. Class "RelationalHypothesis"
E4. Class "AssociationalHypothesis"
E5. Class "DifferentialHypothesis"
E6. Class "Outcome"
E7. Class "Factor"
E8. Class "Assertion"
E9. Class "RelationSpecification"
E10. Class "LinearRelation"
E11. Class "MonotonicRelation"
E12. Class "LogisticRelation"
E13. Class "MathematicalRelation"

Relationships:
R1. Generalization from E2 to E1
R2. Generalization from E3 to E1
R3. Generalization from E4 to E3
R4. Generalization from E5 to E3
R5. Association from E1 to E6 "hypothesis_dependentVariable_1"
R6. Association with aggregation=composite from E4 to E9 "associationalHypothesis_relationSpec_1"
R7. Association from E3 to E7 "relationalHypothesis_independentVariable_1"
R8. Association with aggregation=composite from E2 to E8 "descriptiveHypothesis_assertion_1"
R9. Generalization from E10 to E13
R10. Generalization from E11 to E13
R11. Generalization from E12 to E13
R12. Generalization from E13 to E9
