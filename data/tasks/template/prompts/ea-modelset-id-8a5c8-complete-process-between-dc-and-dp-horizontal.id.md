Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 19 hubungan.
Judul: Complete process between DC and DP (horizontal)

Elemen:
E1. BusinessRole "User"
E2. BusinessProcess "Execute Public Service"
E3. BusinessRole "Data Consumer"
E4. BusinessEvent "Need for data already provided to data provider" (di dalam E2)
E5. BusinessProcess "Authenticate user" (di dalam E2)
E6. BusinessProcess "Ask for data retrieval from other authority" (di dalam E2)
E7. BusinessProcess "Ask for consent to retrieve personal data" (di dalam E2)
E8. BusinessProcess "Find and retrieve data from data provider" (di dalam E2)
E9. BusinessObject "Identity" (di dalam E2)
E10. BusinessObject "Explicit Request" (di dalam E2)
E11. BusinessObject "Consent" (di dalam E2)
E12. BusinessObject "Data Request"
E13. BusinessObject "Requested Data"
E14. BusinessProcess "Provide data"
E15. BusinessRole "Data Provider"
E16. BusinessProcess "Check legitimacy of request" (di dalam E14)
E17. BusinessProcess "FInd data of user" (di dalam E14)
E18. BusinessProcess "Send response" (di dalam E14)

Hubungan:
R1. Assignment dari E3 ke E2
R2. Assignment dari E15 ke E14
R3. Serving dari E2 ke E1
R4. Access dengan accessType=Read dari E2 ke E13
R5. Access dengan accessType=Write dari E8 ke E12
R6. Triggering dari E4 ke E5
R7. Access dengan accessType=Write dari E5 ke E9
R8. Triggering dari E5 ke E6
R9. Access dengan accessType=Write dari E6 ke E10
R10. Triggering dari E6 ke E7
R11. Access dengan accessType=Write dari E7 ke E11
R12. Triggering dari E7 ke E8
R13. Access dengan accessType=Read dari E14 ke E12
R14. Triggering dari E16 ke E17
R15. Access dengan accessType=Write dari E18 ke E13
R16. Triggering dari E17 ke E18
R17. Aggregation dari E12 ke E9
R18. Aggregation dari E12 ke E11
R19. Aggregation dari E12 ke E10
