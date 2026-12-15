Draw the following UML diagram in UML XMI. It has 13 elements and 13 relationships.
Title: SEDL-MainDiagram

Elements:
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

Relationships:
R1. Association with aggregation=composite from E1 to E2
R2. Realization from E3 to E2 "RealizationGoal"
R3. Realization from E4 to E2 "RealizationGoal2"
R4. Association with aggregation=composite from E1 to E5
R5. Realization from E7 to E5 "RealizationAbstract2"
R6. Realization from E6 to E5 "RealizationAbstract"
R7. Generalization from E8 to E1
R8. Association with aggregation=composite from E8 to E10
R9. Association with aggregation=composite from E8 to E9
R10. Association with aggregation=composite from E8 to E11
R11. Association with aggregation=composite from E1 to E12
R12. Association with aggregation=composite from E9 to E13 "configuration_execution_1"
R13. Association with aggregation=composite from E9 to E12 "configuration_context_1"
