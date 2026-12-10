Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 13 hubungan.
Judul: Data Retrieval - Functional View

Elemen:
E1. BusinessProcess "Identify and Authenticate User" (di dalam E24)
E2. BusinessProcess "Identify Required Evidence" (di dalam E24)
E3. BusinessProcess "Manage User Request to Retrieve Evidence" (di dalam E24)
E4. BusinessProcess "Manage User Consent to Retrieve Personal Data" (di dalam E24)
E5. BusinessProcess "Find and Retrieve Evidence from DP" (di dalam E24)
E6. BusinessProcess "Process Evidence" (di dalam E24)
E7. BusinessFunction "Identification and Authentication"
E8. BusinessFunction "Procedure and Evidence Management"
E9. BusinessFunction "Procedure Authorization Management"
E10. BusinessFunction "Cross-Border Evidence Exchange"
E11. BusinessFunction "Procedure and Evidence Mapping" (di dalam E8)
E12. BusinessFunction "Data Subject Authorization" (di dalam E9)
E13. BusinessFunction "Competent Authority Communication" (di dalam E10)
E14. BusinessFunction "Data Provider Management" (di dalam E10)
E15. BusinessFunction "Data Provider Discovery" (di dalam E14)
E16. BusinessFunction "Evidence Submission" (di dalam E13)
E17. BusinessFunction "Data Protection"
E18. BusinessFunction "Evidence Reception" (di dalam E13)
E19. BusinessFunction "Evidence Semantics Management" (di dalam E10)
E20. BusinessRole "Identity Provider"
E21. BusinessFunction "Evidence Semantics Mapping" (di dalam E19)
E22. BusinessFunction "Evidence Requesting" (di dalam E13)
E23. BusinessActor "MS-B IdP Organisation"
E24. BusinessRole "Data Consumer"
E25. BusinessActor "MS-A Administation"

Hubungan:
R1. Serving dari E7 ke E1
R2. Assignment dari E20 ke E7
R3. Serving dari E10 ke E5
R4. Assignment dari E24 ke E9
R5. Assignment dari E24 ke E8
R6. Assignment dari E25 ke E24
R7. Assignment dari E23 ke E20
R8. Serving dari E11 ke E2
R9. Flow dari E1 ke E2
R10. Flow dari E2 ke E3
R11. Flow dari E3 ke E4
R12. Flow dari E4 ke E5
R13. Flow dari E5 ke E6
