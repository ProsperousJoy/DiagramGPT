Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 13 relationships.
Title: user-request-interaction

Elements:
E1. BusinessInteraction "Manage User Request to Retrieve Evidence"
E2. BusinessInteraction "Manage User Consent to Retrieve Personal Data"
E3. BusinessProcess "Request Explicit User Request" (inside E1)
E4. BusinessProcess "Provide Explicit Request" (inside E1)
E5. BusinessProcess "Record Explicit User Request" (inside E1)
E6. BusinessProcess "Request User Consent" (inside E2)
E7. BusinessProcess "Provide User Consent" (inside E2)
E8. BusinessProcess "Record User Consent" (inside E2)
E9. BusinessRole "User"
E10. BusinessRole "Data Consumer"
E11. BusinessFunction "User Request Management" (inside E10)
E12. BusinessFunction "User Consent Management" (inside E10)
E13. BusinessObject "Explicit User Request"
E14. BusinessObject "User Consent"

Relationships:
R1. Flow from E1 to E2
R2. Flow from E3 to E4
R3. Flow from E4 to E5
R4. Flow from E6 to E7
R5. Flow from E7 to E8
R6. Assignment from E9 to E7
R7. Assignment from E9 to E4
R8. Serving from E11 to E3
R9. Serving from E11 to E5
R10. Access with accessType=ReadWrite from E11 to E13
R11. Serving from E12 to E6
R12. Serving from E12 to E8
R13. Access with accessType=ReadWrite from E12 to E14
