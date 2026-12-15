Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 19 relationships.
Title: Complete process between DC and DP (horizontal)

Elements:
E1. BusinessRole "User"
E2. BusinessProcess "Execute Public Service"
E3. BusinessRole "Data Consumer"
E4. BusinessEvent "Need for data already provided to data provider" (inside E2)
E5. BusinessProcess "Authenticate user" (inside E2)
E6. BusinessProcess "Ask for data retrieval from other authority" (inside E2)
E7. BusinessProcess "Ask for consent to retrieve personal data" (inside E2)
E8. BusinessProcess "Find and retrieve data from data provider" (inside E2)
E9. BusinessObject "Identity" (inside E2)
E10. BusinessObject "Explicit Request" (inside E2)
E11. BusinessObject "Consent" (inside E2)
E12. BusinessObject "Data Request"
E13. BusinessObject "Requested Data"
E14. BusinessProcess "Provide data"
E15. BusinessRole "Data Provider"
E16. BusinessProcess "Check legitimacy of request" (inside E14)
E17. BusinessProcess "FInd data of user" (inside E14)
E18. BusinessProcess "Send response" (inside E14)

Relationships:
R1. Assignment from E3 to E2
R2. Assignment from E15 to E14
R3. Serving from E2 to E1
R4. Access with accessType=Read from E2 to E13
R5. Access with accessType=Write from E8 to E12
R6. Triggering from E4 to E5
R7. Access with accessType=Write from E5 to E9
R8. Triggering from E5 to E6
R9. Access with accessType=Write from E6 to E10
R10. Triggering from E6 to E7
R11. Access with accessType=Write from E7 to E11
R12. Triggering from E7 to E8
R13. Access with accessType=Read from E14 to E12
R14. Triggering from E16 to E17
R15. Access with accessType=Write from E18 to E13
R16. Triggering from E17 to E18
R17. Aggregation from E12 to E9
R18. Aggregation from E12 to E11
R19. Aggregation from E12 to E10
