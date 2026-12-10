Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 13 relationships.
Title: DC process (explicit req => consent)

Elements:
E1. BusinessRole "User"
E2. BusinessProcess "Execute Public Service"
E3. BusinessRole "Data Consumer"
E4. BusinessEvent "Need for evidence" (inside E2)
E5. BusinessProcess "Authenticate user" (inside E2)
E6. BusinessProcess "Ask user for confirmation of evidence retrieval from other authority" (inside E2)
E7. BusinessProcess "Find and retrieve evidence from data provider" (inside E2)
E8. AndJunction "Junction" (inside E2)
E9. AndJunction "Junction" (inside E2)
E10. BusinessObject "Explicit Request"
E11. BusinessObject "Evidence Request"
E12. BusinessObject "Identity attributes"

Relationships:
R1. Assignment from E3 to E2
R2. Serving from E2 to E1
R3. Access with accessType=Write from E6 to E10
R4. Triggering from E6 to E9
R5. Access with accessType=Write from E7 to E11
R6. Triggering from E4 to E5
R7. Access with accessType=Write from E5 to E12
R8. Triggering from E5 to E8
R9. Triggering from E8 to E6
R10. Triggering from E8 to E9
R11. Triggering from E9 to E7
R12. Aggregation from E11 to E10
R13. Aggregation from E11 to E12
