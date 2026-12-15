Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 24 relationships.
Title: dc-dp-ops-process

Elements:
E1. BusinessService "Public eService"
E2. BusinessRole "User"
E3. BusinessActor "Legal Entity"
E4. BusinessProcess "Execute Once Only Principle"
E5. BusinessRole "Data Consumer"
E6. BusinessActor "Competent Authority"
E7. BusinessProcess "Authenticate User" (inside E4)
E8. BusinessProcess "Identify Required Evidence" (inside E4)
E9. BusinessProcess "Ask User Confirmation for Evidence Retrieval" (inside E4)
E10. BusinessProcess "Find DP and Request Evidence from DP" (inside E4)
E11. BusinessProcess "Process Evidence" (inside E4)
E12. BusinessObject "User Identity" (inside E4)
E13. BusinessObject "User Explicit Request"
E14. BusinessObject "Evidence Request"
E15. BusinessObject "Evidence"
E16. BusinessProcess "Provide Evidence"
E17. BusinessRole "Data Provider"
E18. BusinessObject "User Data" (inside E16)
E19. BusinessProcess "Check Legitimacy of Evidence Request" (inside E16)
E20. BusinessProcess "Authorize User to Access Evidence" (inside E16)
E21. BusinessProcess "Extract Data for User" (inside E16)
E22. BusinessProcess "Issue Evidence to Requesting CA" (inside E16)

Relationships:
R1. Realization from E4 to E1
R2. Flow from E9 to E10
R3. Access with accessType=Write from E9 to E13
R4. Flow from E10 to E11
R5. Access with accessType=Write from E10 to E14
R6. Access with accessType=Read from E11 to E15
R7. Flow from E7 to E8
R8. Access with accessType=Write from E7 to E12
R9. Flow from E8 to E9
R10. Aggregation from E14 to E13
R11. Aggregation from E14 to E12
R12. Aggregation from E15 to E18
R13. Access with accessType=Read from E16 to E14
R14. Flow from E19 to E20
R15. Flow from E21 to E22
R16. Access with accessType=Write from E21 to E18
R17. Access with accessType=Write from E22 to E15
R18. Flow from E20 to E21
R19. Assignment from E5 to E4
R20. Assignment from E17 to E16
R21. Serving from E1 to E2
R22. Assignment from E3 to E2
R23. Assignment from E6 to E5
R24. Assignment from E6 to E17
