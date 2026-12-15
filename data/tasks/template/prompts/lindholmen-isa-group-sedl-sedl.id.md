Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 16 elemen dan 15 hubungan.
Judul: SEDL

Elemen:
E1. Class "Context"
E2. Class "Hypothesis"
E3. Class "Design"
E4. Class "AnalysisResult"
E5. Class "Execution"
E6. Class "ControlledExperiment"
E7. Class "Configuration"
E8. Class "SEDLBase"
E9. Class "SEDLEntity"
E10. Class "EmpiricalStudy"
E11. Interface "Abstract"
E12. Class "SimpleAbstract"
E13. Class "StructuredAbstract"
E14. Interface "Goal"
E15. Class "SimpleGoal"
E16. Class "GQMGoal"

Hubungan:
R1. Association dengan aggregation=composite dari E10 ke E1
R2. Association dengan aggregation=composite dari E6 ke E2
R3. Association dengan aggregation=composite dari E6 ke E3
R4. Association dengan aggregation=composite dari E6 ke E7
R5. Generalization dari E6 ke E10
R6. Generalization dari E9 ke E8
R7. Generalization dari E10 ke E9
R8. Association dengan aggregation=composite dari E7 ke E5 "configuration_execution_1"
R9. Association dengan aggregation=composite dari E5 ke E4 "execution_analysisResult_1"
R10. Realization dari E12 ke E11 "RealizationAbstract"
R11. Realization dari E13 ke E11 "RealizationAbstract2"
R12. Association dengan aggregation=composite dari E10 ke E11
R13. Association dengan aggregation=composite dari E10 ke E14
R14. Realization dari E15 ke E14 "RealizationGoal"
R15. Realization dari E16 ke E14 "RealizationGoal2"
