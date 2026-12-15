Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 23 relationships.
Title: end-to-end-interaction

Elements:
E1. BusinessService "Cross-Border Public eService"
E2. BusinessRole "Public Service Provider"
E3. BusinessInteraction "Cross-Border Public eService Delivery"
E4. BusinessInteraction "Identify and Authenticate User" (inside E3)
E5. BusinessInteraction "Manage User Request to Retrieve Evidence" (inside E3)
E6. BusinessInteraction "Manage User Consent to Retrieve Personal Data" (inside E3)
E7. BusinessInteraction "Find and Retrieve Evidence" (inside E3)
E8. BusinessInteraction "Review and Process Evidence" (inside E3)
E9. BusinessRole "Identity Provider"
E10. BusinessRole "User"
E11. BusinessRole "Data Consumer"
E12. BusinessRole "Data Provider"
E13. BusinessActor "MS-B IdP Organisation"
E14. BusinessActor "Legal Entity"
E15. BusinessActor "Competent Authority"

Relationships:
R1. Assignment from E11 to E5
R2. Assignment from E11 to E6
R3. Assignment from E11 to E7
R4. Assignment from E11 to E8
R5. Assignment from E11 to E4
R6. Assignment from E12 to E7
R7. Assignment from E10 to E4
R8. Assignment from E10 to E5
R9. Assignment from E10 to E6
R10. Assignment from E10 to E8
R11. Assignment from E9 to E4
R12. Serving from E1 to E10
R13. Realization from E3 to E1
R14. Flow from E4 to E5
R15. Flow from E5 to E6
R16. Flow from E6 to E7
R17. Flow from E7 to E8
R18. Assignment from E15 to E11
R19. Assignment from E15 to E12
R20. Assignment from E15 to E2
R21. Assignment from E14 to E10
R22. Assignment from E13 to E9
R23. Assignment from E2 to E1
