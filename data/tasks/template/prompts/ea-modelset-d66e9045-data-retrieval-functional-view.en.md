Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 13 relationships.
Title: Data Retrieval - Functional View

Elements:
E1. BusinessProcess "Identify and Authenticate User" (inside E24)
E2. BusinessProcess "Identify Required Evidence" (inside E24)
E3. BusinessProcess "Manage User Request to Retrieve Evidence" (inside E24)
E4. BusinessProcess "Manage User Consent to Retrieve Personal Data" (inside E24)
E5. BusinessProcess "Find and Retrieve Evidence from DP" (inside E24)
E6. BusinessProcess "Process Evidence" (inside E24)
E7. BusinessFunction "Identification and Authentication"
E8. BusinessFunction "Procedure and Evidence Management"
E9. BusinessFunction "Procedure Authorization Management"
E10. BusinessFunction "Cross-Border Evidence Exchange"
E11. BusinessFunction "Procedure and Evidence Mapping" (inside E8)
E12. BusinessFunction "Data Subject Authorization" (inside E9)
E13. BusinessFunction "Competent Authority Communication" (inside E10)
E14. BusinessFunction "Data Provider Management" (inside E10)
E15. BusinessFunction "Data Provider Discovery" (inside E14)
E16. BusinessFunction "Evidence Submission" (inside E13)
E17. BusinessFunction "Data Protection"
E18. BusinessFunction "Evidence Reception" (inside E13)
E19. BusinessFunction "Evidence Semantics Management" (inside E10)
E20. BusinessRole "Identity Provider"
E21. BusinessFunction "Evidence Semantics Mapping" (inside E19)
E22. BusinessFunction "Evidence Requesting" (inside E13)
E23. BusinessActor "MS-B IdP Organisation"
E24. BusinessRole "Data Consumer"
E25. BusinessActor "MS-A Administation"

Relationships:
R1. Serving from E7 to E1
R2. Assignment from E20 to E7
R3. Serving from E10 to E5
R4. Assignment from E24 to E9
R5. Assignment from E24 to E8
R6. Assignment from E25 to E24
R7. Assignment from E23 to E20
R8. Serving from E11 to E2
R9. Flow from E1 to E2
R10. Flow from E2 to E3
R11. Flow from E3 to E4
R12. Flow from E4 to E5
R13. Flow from E5 to E6
