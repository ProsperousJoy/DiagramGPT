Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 19 relationships.
Title: bi-businter-overview

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessFunction "User Management"
E3. BusinessFunction "Evidence Retrieval"
E4. BusinessService "Evidence Processing"
E5. BusinessFunction "User Identification" (inside E2)
E6. BusinessFunction "Evidence Provider Discovery" (inside E3)
E7. BusinessFunction "Evidence Requesting" (inside E3)
E8. BusinessInteraction "Evidence Request Exchange"
E9. BusinessInteraction "Identity Exchange"
E10. BusinessInteraction "Competent Authority Information Exchange"
E11. BusinessInteraction "Evidence Exchange"
E12. BusinessFunction "Evidence Provisioning"
E13. BusinessService "User Authentication Service"
E14. BusinessService "Competent Authority Lookup Service"
E15. BusinessService "Evidence Request Processing"
E16. BusinessFunction "Evidence Transmission" (inside E12)
E17. BusinessRole "Identity Provider"
E18. BusinessRole "Evidence Service Broker"
E19. BusinessRole "Data Provider"
E20. BusinessFunction "Service Offering Publication"
E21. BusinessInteraction "Service Offering Exchange"
E22. BusinessService "Offering Management Service"

Relationships:
R1. Composition from E16 to E11
R2. Assignment from E17 to E13
R3. Assignment from E1 to E2
R4. Assignment from E1 to E3
R5. Assignment from E1 to E4
R6. Assignment from E19 to E12
R7. Assignment from E19 to E20
R8. Assignment from E19 to E15
R9. Assignment from E18 to E14
R10. Assignment from E18 to E22
R11. Composition from E20 to E21
R12. Composition from E6 to E10
R13. Composition from E7 to E8
R14. Composition from E5 to E9
R15. Serving from E13 to E9
R16. Serving from E14 to E10
R17. Serving from E22 to E21
R18. Serving from E15 to E8
R19. Serving from E4 to E11
