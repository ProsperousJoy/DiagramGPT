Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 18 relationships.
Title: end-to-end-process

Elements:
E1. BusinessRole "User"
E2. BusinessService "Cross-Border Public eService"
E3. BusinessRole "Data Consumer"
E4. BusinessActor "Competent Authority"
E5. BusinessProcess "Identify and Authenticate User" (inside E3)
E6. BusinessProcess "Identify Required Evidence" (inside E3)
E7. BusinessProcess "Manage User Request to Retrieve Evidence" (inside E3)
E8. BusinessProcess "Manage User Consent to Retrieve Personal Data" (inside E3)
E9. BusinessProcess "Find and Retrieve Evidence from DP" (inside E3)
E10. BusinessProcess "Process Evidence" (inside E3)
E11. BusinessObject "Explicit User Request"
E12. BusinessObject "User Consent"
E13. BusinessObject "User Identity"
E14. BusinessObject "Evidence Request"
E15. BusinessObject "Evidence"
E16. BusinessRole "Data Provider"
E17. BusinessProcess "Find and Retrieve Requested Evidence" (inside E16)
E18. BusinessProcess "Provide Evidence to DC" (inside E16)

Relationships:
R1. Serving from E2 to E1
R2. Realization from E3 to E2
R3. Flow from E5 to E6
R4. Access with accessType=Write from E5 to E13
R5. Flow from E6 to E7
R6. Flow from E7 to E8
R7. Access with accessType=Write from E7 to E11
R8. Flow from E8 to E9
R9. Access with accessType=Write from E8 to E12
R10. Flow from E9 to E10
R11. Access with accessType=Write from E9 to E14
R12. Flow from E17 to E18
R13. Access with accessType=Write from E18 to E15
R14. Aggregation from E14 to E12
R15. Aggregation from E14 to E11
R16. Aggregation from E14 to E13
R17. Assignment from E4 to E3
R18. Assignment from E4 to E16
