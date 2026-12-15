Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 24 hubungan.
Judul: dc-dp-ops-process

Elemen:
E1. BusinessService "Public eService"
E2. BusinessRole "User"
E3. BusinessActor "Legal Entity"
E4. BusinessProcess "Execute Once Only Principle"
E5. BusinessRole "Data Consumer"
E6. BusinessActor "Competent Authority"
E7. BusinessProcess "Authenticate User" (di dalam E4)
E8. BusinessProcess "Identify Required Evidence" (di dalam E4)
E9. BusinessProcess "Ask User Confirmation for Evidence Retrieval" (di dalam E4)
E10. BusinessProcess "Find DP and Request Evidence from DP" (di dalam E4)
E11. BusinessProcess "Process Evidence" (di dalam E4)
E12. BusinessObject "User Identity" (di dalam E4)
E13. BusinessObject "User Explicit Request"
E14. BusinessObject "Evidence Request"
E15. BusinessObject "Evidence"
E16. BusinessProcess "Provide Evidence"
E17. BusinessRole "Data Provider"
E18. BusinessObject "User Data" (di dalam E16)
E19. BusinessProcess "Check Legitimacy of Evidence Request" (di dalam E16)
E20. BusinessProcess "Authorize User to Access Evidence" (di dalam E16)
E21. BusinessProcess "Extract Data for User" (di dalam E16)
E22. BusinessProcess "Issue Evidence to Requesting CA" (di dalam E16)

Hubungan:
R1. Realization dari E4 ke E1
R2. Flow dari E9 ke E10
R3. Access dengan accessType=Write dari E9 ke E13
R4. Flow dari E10 ke E11
R5. Access dengan accessType=Write dari E10 ke E14
R6. Access dengan accessType=Read dari E11 ke E15
R7. Flow dari E7 ke E8
R8. Access dengan accessType=Write dari E7 ke E12
R9. Flow dari E8 ke E9
R10. Aggregation dari E14 ke E13
R11. Aggregation dari E14 ke E12
R12. Aggregation dari E15 ke E18
R13. Access dengan accessType=Read dari E16 ke E14
R14. Flow dari E19 ke E20
R15. Flow dari E21 ke E22
R16. Access dengan accessType=Write dari E21 ke E18
R17. Access dengan accessType=Write dari E22 ke E15
R18. Flow dari E20 ke E21
R19. Assignment dari E5 ke E4
R20. Assignment dari E17 ke E16
R21. Serving dari E1 ke E2
R22. Assignment dari E3 ke E2
R23. Assignment dari E6 ke E5
R24. Assignment dari E6 ke E17
