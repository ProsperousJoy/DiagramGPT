Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 29 relationships.
Title: Microservice Infraestrutura Depedency

Elements:
E1. Node "Frontend Node"
E2. Node "Auth Node"
E3. Node "Analysis Node"
E4. Node "Library Node"
E5. Node "Account Node"
E6. Node "Model Node"
E7. Node "Settings Node"
E8. Node "Organization Node"
E9. Node "Load Node"
E10. Node "Database Node"
E11. Node "Queue Manager Node"
E12. SystemSoftware "Neo4j Server" (inside E10)
E13. SystemSoftware "MongoDB Server" (inside E10)
E14. Node "SaaS Tool Storage"
E15. Artifact "analysisdb (Documento/Graph)" (inside E14)
E16. Artifact "librarydb (Document)" (inside E14)
E17. Artifact "modeldb (Document)" (inside E14)
E18. Artifact "accountdb (Document)" (inside E14)
E19. Artifact "settingsdb (Document)" (inside E14)
E20. Artifact "organizationdb (Document)" (inside E14)
E21. Artifact "authdb (Document)" (inside E14)

Relationships:
R1. Serving from E14 to E2
R2. Serving from E15 to E12
R3. Serving from E16 to E13
R4. Serving from E17 to E13
R5. Serving from E18 to E13
R6. Serving from E19 to E13
R7. Serving from E20 to E13
R8. Serving from E21 to E13
R9. Serving from E3 to E1
R10. Serving from E3 to E9
R11. Serving from E4 to E1
R12. Serving from E4 to E9
R13. Serving from E6 to E1
R14. Serving from E6 to E9
R15. Serving from E5 to E1
R16. Serving from E5 to E9
R17. Serving from E10 to E6
R18. Serving from E10 to E5
R19. Serving from E10 to E4
R20. Serving from E10 to E3
R21. Serving from E10 to E7
R22. Serving from E10 to E8
R23. Serving from E11 to E9
R24. Serving from E9 to E1
R25. Serving from E2 to E1
R26. Serving from E7 to E9
R27. Serving from E7 to E1
R28. Serving from E8 to E9
R29. Serving from E8 to E1
