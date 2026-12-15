Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 16 relationships.
Title: DC process

Elements:
E1. BusinessRole "User"
E2. BusinessProcess "Execute Public Service"
E3. BusinessRole "Data Consumer"
E4. BusinessEvent "Need for data already provided to data provider" (inside E2)
E5. BusinessProcess "Authenticate user" (inside E2)
E6. BusinessProcess "Ask for data retrieval from other authority" (inside E2)
E7. BusinessProcess "Ask for consent to retrieve personal data" (inside E2)
E8. BusinessProcess "Find and retrieve data from data provider" (inside E2)
E9. AndJunction "Junction" (inside E2)
E10. AndJunction "Junction" (inside E2)
E11. BusinessObject "Identity"
E12. BusinessObject "Explicit Request"
E13. BusinessObject "Consent"
E14. BusinessObject "Data Request"

Relationships:
R1. Assignment from E3 to E2
R2. Serving from E2 to E1
R3. Triggering from E6 to E9
R4. Access with accessType=Write from E6 to E12
R5. Triggering from E9 to E7
R6. Triggering from E9 to E10
R7. Triggering from E7 to E10
R8. Access with accessType=Write from E7 to E13
R9. Triggering from E10 to E8
R10. Access with accessType=Write from E8 to E14
R11. Triggering from E4 to E5
R12. Triggering from E5 to E6
R13. Access with accessType=Write from E5 to E11
R14. Aggregation from E14 to E13
R15. Aggregation from E14 to E12
R16. Aggregation from E14 to E11
