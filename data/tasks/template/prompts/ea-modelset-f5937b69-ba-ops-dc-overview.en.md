Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 16 relationships.
Title: ba-ops-dc-overview

Elements:
E1. BusinessProcess "Execute Once Only Principle"
E2. BusinessProcess "Authenticate User" (inside E1)
E3. BusinessProcess "Identify Required Evidence" (inside E1)
E4. BusinessProcess "Ask User Confirmation for Evidence Retrieval" (inside E1)
E5. BusinessProcess "Find DP and Request Evidence from DP" (inside E1)
E6. BusinessProcess "Process Evidence" (inside E1)
E7. BusinessRole "Data Consumer"
E8. BusinessFunction "User Management" (inside E7)
E9. BusinessFunction "Evidence Retrieval" (inside E7)
E10. BusinessFunction "Evidence Management" (inside E7)
E11. BusinessFunction "Evidence Processing" (inside E7)
E12. BusinessFunction "Consent Collection" (inside E8)
E13. BusinessFunction "Evidence Provider Discovery" (inside E9)
E14. BusinessFunction "Evidence Identification" (inside E10)
E15. BusinessFunction "User Identification" (inside E8)
E16. BusinessFunction "Evidence Requesting" (inside E9)
E17. BusinessFunction "User Approval" (inside E8)
E18. BusinessFunction "Evidence Interpretation" (inside E10)
E19. BusinessInteraction "Identity Exchange"
E20. BusinessInteraction "Competent Authority Information Exchange"
E21. BusinessInteraction "Evidence Request Exchange"

Relationships:
R1. Assignment from E7 to E1
R2. Serving from E15 to E2
R3. Composition from E15 to E19
R4. Serving from E12 to E4
R5. Serving from E17 to E6
R6. Serving from E16 to E5
R7. Composition from E16 to E21
R8. Serving from E13 to E5
R9. Composition from E13 to E20
R10. Serving from E14 to E3
R11. Serving from E18 to E6
R12. Serving from E11 to E6
R13. Flow from E2 to E3
R14. Flow from E3 to E4
R15. Flow from E4 to E5
R16. Flow from E5 to E6
