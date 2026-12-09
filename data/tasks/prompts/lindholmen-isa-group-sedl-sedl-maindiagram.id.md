Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 13 hubungan.
Judul: SEDL-MainDiagram

Elemen:
E1. Class "EmpiricalStudy"
E2. Interface "Goal"
E3. Class "SimpleGoal"
E4. Class "GQMGoal"
E5. Interface "Abstract"
E6. Class "SimpleAbstract"
E7. Class "StructuredAbstract"
E8. Class "ControlledExperiment"
E9. Class "Configuration"
E10. Class "Design"
E11. Class "Hypothesis"
E12. Class "Context"
E13. Class "Execution"

Hubungan:
R1. Association dengan aggregation=composite dari E1 ke E2
R2. Realization dari E3 ke E2 "RealizationGoal"
R3. Realization dari E4 ke E2 "RealizationGoal2"
R4. Association dengan aggregation=composite dari E1 ke E5
R5. Realization dari E7 ke E5 "RealizationAbstract2"
R6. Realization dari E6 ke E5 "RealizationAbstract"
R7. Generalization dari E8 ke E1
R8. Association dengan aggregation=composite dari E8 ke E10
R9. Association dengan aggregation=composite dari E8 ke E9
R10. Association dengan aggregation=composite dari E8 ke E11
R11. Association dengan aggregation=composite dari E1 ke E12
R12. Association dengan aggregation=composite dari E9 ke E13 "configuration_execution_1"
R13. Association dengan aggregation=composite dari E9 ke E12 "configuration_context_1"
