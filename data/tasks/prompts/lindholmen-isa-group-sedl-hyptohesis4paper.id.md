Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: Hyptohesis4Paper

Elemen:
E1. Class "Hypothesis"
E2. Class "DescriptiveHypothesis"
E3. Class "RelationalHypothesis"
E4. Class "AssociationalHypothesis"
E5. Class "DifferentialHypothesis"
E6. Class "Outcome"
E7. Class "Factor"
E8. Class "Assertion"

Hubungan:
R1. Generalization dari E4 ke E3
R2. Generalization dari E2 ke E1
R3. Generalization dari E3 ke E1
R4. Generalization dari E5 ke E3
R5. Association dari E1 ke E6 "hypothesis_dependentVariable_1"
R6. Association dari E3 ke E7 "relationalHypothesis_independentVariable_1"
R7. Association dengan aggregation=composite dari E2 ke E8 "descriptiveHypothesis_assertion_1"
