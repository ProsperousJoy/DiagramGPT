Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 10 relationships.
Title: identification-interaction

Elements:
E1. BusinessInteraction "Identify and Authenticate User"
E2. BusinessProcess "Record User Identity" (inside E1)
E3. BusinessProcess "Request User Identity" (inside E1)
E4. BusinessProcess "Identify User" (inside E1)
E5. BusinessProcess "Provide Identity Claim" (inside E1)
E6. BusinessProcess "Authenticate User Identity" (inside E1)
E7. BusinessRole "Identity Provider"
E8. BusinessRole "User"
E9. BusinessRole "Data Consumer"
E10. BusinessFunction "electronic Identification" (inside E7)
E11. BusinessFunction "Identification" (inside E8)
E12. BusinessFunction "User Identity Management" (inside E9)
E13. BusinessFunction "Authentication" (inside E7)
E14. BusinessObject "User Identity"

Relationships:
R1. Flow from E4 to E5
R2. Flow from E5 to E6
R3. Flow from E6 to E2
R4. Flow from E3 to E4
R5. Serving from E11 to E5
R6. Serving from E10 to E4
R7. Serving from E10 to E6
R8. Serving from E12 to E2
R9. Serving from E12 to E3
R10. Access with accessType=Write from E12 to E14
