Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 18 hubungan.
Judul: end-to-end-process

Elemen:
E1. BusinessRole "User"
E2. BusinessService "Cross-Border Public eService"
E3. BusinessRole "Data Consumer"
E4. BusinessActor "Competent Authority"
E5. BusinessProcess "Identify and Authenticate User" (di dalam E3)
E6. BusinessProcess "Identify Required Evidence" (di dalam E3)
E7. BusinessProcess "Manage User Request to Retrieve Evidence" (di dalam E3)
E8. BusinessProcess "Manage User Consent to Retrieve Personal Data" (di dalam E3)
E9. BusinessProcess "Find and Retrieve Evidence from DP" (di dalam E3)
E10. BusinessProcess "Process Evidence" (di dalam E3)
E11. BusinessObject "Explicit User Request"
E12. BusinessObject "User Consent"
E13. BusinessObject "User Identity"
E14. BusinessObject "Evidence Request"
E15. BusinessObject "Evidence"
E16. BusinessRole "Data Provider"
E17. BusinessProcess "Find and Retrieve Requested Evidence" (di dalam E16)
E18. BusinessProcess "Provide Evidence to DC" (di dalam E16)

Hubungan:
R1. Serving dari E2 ke E1
R2. Realization dari E3 ke E2
R3. Flow dari E5 ke E6
R4. Access dengan accessType=Write dari E5 ke E13
R5. Flow dari E6 ke E7
R6. Flow dari E7 ke E8
R7. Access dengan accessType=Write dari E7 ke E11
R8. Flow dari E8 ke E9
R9. Access dengan accessType=Write dari E8 ke E12
R10. Flow dari E9 ke E10
R11. Access dengan accessType=Write dari E9 ke E14
R12. Flow dari E17 ke E18
R13. Access dengan accessType=Write dari E18 ke E15
R14. Aggregation dari E14 ke E12
R15. Aggregation dari E14 ke E11
R16. Aggregation dari E14 ke E13
R17. Assignment dari E4 ke E3
R18. Assignment dari E4 ke E16
