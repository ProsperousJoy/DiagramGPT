Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 12 hubungan.
Judul: HypothesisClassDiagram

Elemen:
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

Hubungan:
R1. Generalization dari E2 ke E1
R2. Generalization dari E3 ke E1
R3. Generalization dari E4 ke E3
R4. Generalization dari E5 ke E3
R5. Association dari E1 ke E6 "hypothesis_dependentVariable_1"
R6. Association dengan aggregation=composite dari E4 ke E9 "associationalHypothesis_relationSpec_1"
R7. Association dari E3 ke E7 "relationalHypothesis_independentVariable_1"
R8. Association dengan aggregation=composite dari E2 ke E8 "descriptiveHypothesis_assertion_1"
R9. Generalization dari E10 ke E13
R10. Generalization dari E11 ke E13
R11. Generalization dari E12 ke E13
R12. Generalization dari E13 ke E9
