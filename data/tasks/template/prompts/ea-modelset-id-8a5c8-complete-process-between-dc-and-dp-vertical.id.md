Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 19 hubungan.
Judul: Complete process between DC and DP (vertical)

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Data Provider"
E3. BusinessRole "User"
E4. BusinessProcess "Execute Public Service"
E5. BusinessProcess "Provide data"
E6. BusinessEvent "Need for data already provided to data provider" (di dalam E4)
E7. BusinessProcess "Authenticate user" (di dalam E4)
E8. BusinessObject "Identity"
E9. BusinessProcess "Ask for data retrieval from other authority" (di dalam E4)
E10. BusinessObject "Explicit Request"
E11. BusinessProcess "Ask for consent to retrieve personal data" (di dalam E4)
E12. BusinessObject "Consent"
E13. BusinessProcess "Find and retrieve data from data provider" (di dalam E4)
E14. BusinessProcess "Check legitimacy of request" (di dalam E5)
E15. BusinessObject "Data Request"
E16. BusinessProcess "FInd data of user" (di dalam E5)
E17. BusinessObject "Requested Data"
E18. BusinessProcess "Send response" (di dalam E5)

Hubungan:
R1. Assignment dari E1 ke E4
R2. Assignment dari E2 ke E5
R3. Serving dari E4 ke E3
R4. Access dengan accessType=Read dari E4 ke E17
R5. Access dengan accessType=Write dari E13 ke E15
R6. Triggering dari E6 ke E7
R7. Access dengan accessType=Write dari E7 ke E8
R8. Triggering dari E7 ke E9
R9. Access dengan accessType=Write dari E9 ke E10
R10. Triggering dari E9 ke E11
R11. Access dengan accessType=Write dari E11 ke E12
R12. Triggering dari E11 ke E13
R13. Aggregation dari E15 ke E8
R14. Aggregation dari E15 ke E12
R15. Aggregation dari E15 ke E10
R16. Access dengan accessType=Read dari E5 ke E15
R17. Triggering dari E14 ke E16
R18. Access dengan accessType=Write dari E18 ke E17
R19. Triggering dari E16 ke E18
