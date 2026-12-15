Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 13 relationships.
Title: Information Architecture

Elements:
E1. Artifact "accountdb (Document)"
E2. Artifact "organizationdb (Document)"
E3. Artifact "settingsdb (Document)"
E4. DataObject "Plan Usage"
E5. DataObject "Plan"
E6. DataObject "Organization"
E7. DataObject "Project"
E8. DataObject "User Settings"
E9. DataObject "Organization Settings"
E10. DataObject "Project Settings"
E11. DataObject "Landscape"
E12. DataObject "Views" (inside E11)
E13. DataObject "Assets"
E14. DataObject "Gap"
E15. DataObject "Aktect Model (ModelSeed)"
E16. DataObject "Graph Model"
E17. DataObject "User"
E18. Artifact "librarydb (Document)"
E19. Artifact "modeldb (Document)"
E20. Artifact "analysisdb (Documento/Graph)"
E21. Artifact "authdb (Document)"

Relationships:
R1. Realization from E1 to E4
R2. Realization from E1 to E5
R3. Realization from E20 to E16
R4. Realization from E21 to E17
R5. Realization from E18 to E11
R6. Realization from E19 to E13
R7. Realization from E19 to E14
R8. Realization from E19 to E15
R9. Realization from E2 to E6
R10. Realization from E2 to E7
R11. Realization from E3 to E9
R12. Realization from E3 to E8
R13. Realization from E3 to E10
