Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: DatasetSpecificationClassDiagram

Elemen:
E1. Class "DatasetSpecification"
E2. Class "Filter"
E3. Class "Projection"
E4. Class "GroupFilter"
E5. Class "ValuationFilter"
E6. Class "VariableValuation"
E7. Class "Variable"
E8. Class "GroupingProjection"

Hubungan:
R1. Association dengan aggregation=composite dari E1 ke E3 "datasetSpecification_projection_1"
R2. Association dengan aggregation=composite dari E1 ke E2 "atasetSpecification_filter_1"
R3. Generalization dari E4 ke E2
R4. Generalization dari E5 ke E2
R5. Association dengan aggregation=composite dari E5 ke E6 "valuationFilter_variableValuation_2"
R6. Association dari E3 ke E7 "projection_variable_1"
R7. Generalization dari E8 ke E3
