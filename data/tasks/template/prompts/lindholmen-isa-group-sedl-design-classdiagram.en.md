Draw the following UML diagram in UML XMI. It has 7 elements and 6 relationships.
Title: Design-ClassDiagram

Elements:
E1. Class "Design"
E2. Class "Population"
E3. Class "ExperimentalDesign"
E4. Class "SamplingMethod"
E5. Class "Parameter"
E6. Class "Variable"
E7. Class "Variables"

Relationships:
R1. Association with aggregation=composite from E1 to E7
R2. Association with aggregation=composite from E1 to E2 "design_population_1"
R3. Association with aggregation=composite from E1 to E5 "design_parameters"
R4. Association with aggregation=composite from E1 to E3 "design_experimentalDesign_1"
R5. Association with aggregation=composite from E2 to E4 "population_samplingMethod_1"
R6. Association with aggregation=composite from E6 to E7
