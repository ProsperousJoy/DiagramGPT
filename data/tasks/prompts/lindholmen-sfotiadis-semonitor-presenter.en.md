Draw the following UML diagram in UML XMI. It has 13 elements and 3 relationships.
Title: Presenter

Elements:
E1. Class "ReleaseHistory"
E2. Class "Presenter"
E3. Operation "createNewHistory" (inside E2)
E4. Operation "createReport" (inside E2)
E5. Operation "showLawView" (inside E2)
E6. Operation "showMainView" (inside E2)
E7. Operation "saveReport" (inside E2)
E8. Operation "saveLawEvaluation" (inside E2)
E9. Operation "selectRH" (inside E2)
E10. Class "RHParser"
E11. Class "ReportGenerator"
E12. Class "MainView"
E13. Class "LawView"

Relationships:
R1. Dependency from E2 to E11
R2. Dependency from E2 to E10
R3. Association with aggregation=composite from E1 to E2
