Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 17 elements and 18 relationships.
Title: Complete process between DC and DP

Elements:
E1. BusinessRole "User"
E2. BusinessProcess "Execute Public Service"
E3. BusinessEvent "Need for evidence" (inside E2)
E4. BusinessProcess "Authenticate user" (inside E2)
E5. BusinessProcess "Ask user for confirmation of evidence retrieval from other authority" (inside E2)
E6. BusinessProcess "Find and retrieve evidence from data provider" (inside E2)
E7. BusinessProcess "Process evidence" (inside E2)
E8. BusinessRole "Data Consumer"
E9. BusinessObject "Identity attributes" (inside E2)
E10. BusinessObject "Explicit Request" (inside E2)
E11. BusinessObject "Evidence Request"
E12. BusinessObject "Requested Evidence"
E13. BusinessProcess "Provide data"
E14. BusinessRole "Data Provider"
E15. BusinessProcess "Send response" (inside E13)
E16. BusinessProcess "Check legitimacy of request" (inside E13)
E17. BusinessProcess "FInd data of user" (inside E13)

Relationships:
R1. Assignment from E8 to E2
R2. Assignment from E14 to E13
R3. Serving from E2 to E1
R4. Access with accessType=Read from E2 to E12
R5. Access with accessType=Write from E6 to E11
R6. Triggering from E6 to E7
R7. Triggering from E3 to E4
R8. Access with accessType=Write from E4 to E9
R9. Triggering from E4 to E5
R10. Access with accessType=Write from E5 to E10
R11. Triggering from E5 to E6
R12. Access with accessType=Read from E13 to E11
R13. Triggering from E16 to E17
R14. Access with accessType=Write from E15 to E12
R15. Triggering from E17 to E15
R16. Access with accessType=Read from E17 to E9
R17. Aggregation from E11 to E9
R18. Aggregation from E11 to E10
