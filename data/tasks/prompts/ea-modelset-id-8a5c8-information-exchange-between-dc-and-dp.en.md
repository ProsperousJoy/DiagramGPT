Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 11 relationships.
Title: Information exchange between DC and DP

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Data Provider"
E3. BusinessRole "User"
E4. BusinessProcess "Execute Public Service"
E5. BusinessProcess "Provide data"
E6. BusinessEvent "Need for data already provided to data provider" (inside E4)
E7. BusinessObject "Identity"
E8. BusinessObject "Explicit Request"
E9. BusinessObject "Consent"
E10. BusinessProcess "Find and retrieve data from data provider" (inside E4)
E11. BusinessProcess "Check legitimacy of request" (inside E5)
E12. BusinessObject "Data Request"
E13. BusinessProcess "Send response" (inside E5)
E14. BusinessObject "Requested Data"

Relationships:
R1. Assignment from E1 to E4
R2. Assignment from E2 to E5
R3. Serving from E4 to E3
R4. Access with accessType=Read from E4 to E14
R5. Access with accessType=Write from E10 to E12
R6. Triggering from E6 to E10
R7. Aggregation from E12 to E7
R8. Aggregation from E12 to E9
R9. Aggregation from E12 to E8
R10. Access with accessType=Read from E5 to E12
R11. Access with accessType=Write from E13 to E14
