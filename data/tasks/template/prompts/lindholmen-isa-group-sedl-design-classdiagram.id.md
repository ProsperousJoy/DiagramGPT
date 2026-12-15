Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 7 elemen dan 6 hubungan.
Judul: Design-ClassDiagram

Elemen:
E1. Class "Design"
E2. Class "Population"
E3. Class "ExperimentalDesign"
E4. Class "SamplingMethod"
E5. Class "Parameter"
E6. Class "Variable"
E7. Class "Variables"

Hubungan:
R1. Association dengan aggregation=composite dari E1 ke E7
R2. Association dengan aggregation=composite dari E1 ke E2 "design_population_1"
R3. Association dengan aggregation=composite dari E1 ke E5 "design_parameters"
R4. Association dengan aggregation=composite dari E1 ke E3 "design_experimentalDesign_1"
R5. Association dengan aggregation=composite dari E2 ke E4 "population_samplingMethod_1"
R6. Association dengan aggregation=composite dari E6 ke E7
