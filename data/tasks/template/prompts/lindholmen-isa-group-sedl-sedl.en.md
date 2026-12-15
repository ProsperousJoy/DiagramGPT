Draw the following UML diagram in UML XMI. It has 16 elements and 15 relationships.
Title: SEDL

Elements:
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

Relationships:
R1. Association with aggregation=composite from E10 to E1
R2. Association with aggregation=composite from E6 to E2
R3. Association with aggregation=composite from E6 to E3
R4. Association with aggregation=composite from E6 to E7
R5. Generalization from E6 to E10
R6. Generalization from E9 to E8
R7. Generalization from E10 to E9
R8. Association with aggregation=composite from E7 to E5 "configuration_execution_1"
R9. Association with aggregation=composite from E5 to E4 "execution_analysisResult_1"
R10. Realization from E12 to E11 "RealizationAbstract"
R11. Realization from E13 to E11 "RealizationAbstract2"
R12. Association with aggregation=composite from E10 to E11
R13. Association with aggregation=composite from E10 to E14
R14. Realization from E15 to E14 "RealizationGoal"
R15. Realization from E16 to E14 "RealizationGoal2"
