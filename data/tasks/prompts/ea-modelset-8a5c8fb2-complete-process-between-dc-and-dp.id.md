Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 18 hubungan.
Judul: Complete process between DC and DP

Elemen:
E1. BusinessRole "User"
E2. BusinessProcess "Execute Public Service"
E3. BusinessEvent "Need for evidence" (di dalam E2)
E4. BusinessProcess "Authenticate user" (di dalam E2)
E5. BusinessProcess "Ask user for confirmation of evidence retrieval from other authority" (di dalam E2)
E6. BusinessProcess "Find and retrieve evidence from data provider" (di dalam E2)
E7. BusinessProcess "Process evidence" (di dalam E2)
E8. BusinessRole "Data Consumer"
E9. BusinessObject "Identity attributes" (di dalam E2)
E10. BusinessObject "Explicit Request" (di dalam E2)
E11. BusinessObject "Evidence Request"
E12. BusinessObject "Requested Evidence"
E13. BusinessProcess "Provide data"
E14. BusinessRole "Data Provider"
E15. BusinessProcess "Send response" (di dalam E13)
E16. BusinessProcess "Check legitimacy of request" (di dalam E13)
E17. BusinessProcess "FInd data of user" (di dalam E13)

Hubungan:
R1. Assignment dari E8 ke E2
R2. Assignment dari E14 ke E13
R3. Serving dari E2 ke E1
R4. Access dengan accessType=Read dari E2 ke E12
R5. Access dengan accessType=Write dari E6 ke E11
R6. Triggering dari E6 ke E7
R7. Triggering dari E3 ke E4
R8. Access dengan accessType=Write dari E4 ke E9
R9. Triggering dari E4 ke E5
R10. Access dengan accessType=Write dari E5 ke E10
R11. Triggering dari E5 ke E6
R12. Access dengan accessType=Read dari E13 ke E11
R13. Triggering dari E16 ke E17
R14. Access dengan accessType=Write dari E15 ke E12
R15. Triggering dari E17 ke E15
R16. Access dengan accessType=Read dari E17 ke E9
R17. Aggregation dari E11 ke E9
R18. Aggregation dari E11 ke E10
