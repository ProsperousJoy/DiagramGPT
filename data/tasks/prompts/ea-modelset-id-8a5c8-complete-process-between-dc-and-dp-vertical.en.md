Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 19 relationships.
Title: Complete process between DC and DP (vertical)

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Data Provider"
E3. BusinessRole "User"
E4. BusinessProcess "Execute Public Service"
E5. BusinessProcess "Provide data"
E6. BusinessEvent "Need for data already provided to data provider" (inside E4)
E7. BusinessProcess "Authenticate user" (inside E4)
E8. BusinessObject "Identity"
E9. BusinessProcess "Ask for data retrieval from other authority" (inside E4)
E10. BusinessObject "Explicit Request"
E11. BusinessProcess "Ask for consent to retrieve personal data" (inside E4)
E12. BusinessObject "Consent"
E13. BusinessProcess "Find and retrieve data from data provider" (inside E4)
E14. BusinessProcess "Check legitimacy of request" (inside E5)
E15. BusinessObject "Data Request"
E16. BusinessProcess "FInd data of user" (inside E5)
E17. BusinessObject "Requested Data"
E18. BusinessProcess "Send response" (inside E5)

Relationships:
R1. Assignment from E1 to E4
R2. Assignment from E2 to E5
R3. Serving from E4 to E3
R4. Access with accessType=Read from E4 to E17
R5. Access with accessType=Write from E13 to E15
R6. Triggering from E6 to E7
R7. Access with accessType=Write from E7 to E8
R8. Triggering from E7 to E9
R9. Access with accessType=Write from E9 to E10
R10. Triggering from E9 to E11
R11. Access with accessType=Write from E11 to E12
R12. Triggering from E11 to E13
R13. Aggregation from E15 to E8
R14. Aggregation from E15 to E12
R15. Aggregation from E15 to E10
R16. Access with accessType=Read from E5 to E15
R17. Triggering from E14 to E16
R18. Access with accessType=Write from E18 to E17
R19. Triggering from E16 to E18
