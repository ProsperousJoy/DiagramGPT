Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 24 relationships.
Title: Usage

Elements:
E1. BusinessActor "Worker"
E2. BusinessProcess "Perform Corporative Analysis"
E3. BusinessRole "General Analyst"
E4. BusinessRole "Manager"
E5. BusinessRole "Architect"
E6. BusinessProcess "Export Corporative Model" (inside E2)
E7. BusinessProcess "Get Updated Version of the Enterprise Model" (inside E2)
E8. BusinessProcess "Provide Updated Data" (inside E2)
E9. ApplicationService "Open Exchange File Format Import"
E10. ApplicationService "Open Exchange File Format Export"
E11. ApplicationService "File Versioning"
E12. ApplicationInterface "SaaS Tool Portal"
E13. ApplicationService "Corporative Information Analysis"
E14. ApplicationComponent "SaaS Tool"
E15. ApplicationComponent "Archi"
E16. ApplicationComponent "Git Client"
E17. Artifact "Corporative Model (GRAFICO)"
E18. Node "SaaS Tool Infrastructure"
E19. Node "Client Environment"

Relationships:
R1. Realization from E14 to E13
R2. Realization from E14 to E9
R3. Composition from E14 to E12
R4. Realization from E18 to E14
R5. Realization from E16 to E11
R6. Serving from E17 to E15
R7. Serving from E17 to E16
R8. Realization from E15 to E10
R9. Assignment from E1 to E5
R10. Assignment from E1 to E4
R11. Assignment from E1 to E3
R12. Assignment from E5 to E2
R13. Serving from E10 to E6
R14. Serving from E11 to E7
R15. Triggering from E7 to E6
R16. Triggering from E6 to E8
R17. Serving from E9 to E8
R18. Serving from E12 to E4
R19. Serving from E12 to E5
R20. Serving from E12 to E3
R21. Assignment from E12 to E13
R22. Assignment from E19 to E17
R23. Realization from E19 to E16
R24. Realization from E19 to E15
