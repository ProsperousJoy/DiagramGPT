Draw the following UML diagram in UML XMI. It has 8 elements and 7 relationships.
Title: DatasetSpecificationClassDiagram

Elements:
E1. Class "DatasetSpecification"
E2. Class "Filter"
E3. Class "Projection"
E4. Class "GroupFilter"
E5. Class "ValuationFilter"
E6. Class "VariableValuation"
E7. Class "Variable"
E8. Class "GroupingProjection"

Relationships:
R1. Association with aggregation=composite from E1 to E3 "datasetSpecification_projection_1"
R2. Association with aggregation=composite from E1 to E2 "atasetSpecification_filter_1"
R3. Generalization from E4 to E2
R4. Generalization from E5 to E2
R5. Association with aggregation=composite from E5 to E6 "valuationFilter_variableValuation_2"
R6. Association from E3 to E7 "projection_variable_1"
R7. Generalization from E8 to E3
