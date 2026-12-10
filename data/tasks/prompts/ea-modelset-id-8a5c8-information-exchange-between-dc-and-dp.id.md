Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 11 hubungan.
Judul: Information exchange between DC and DP

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Data Provider"
E3. BusinessRole "User"
E4. BusinessProcess "Execute Public Service"
E5. BusinessProcess "Provide data"
E6. BusinessEvent "Need for data already provided to data provider" (di dalam E4)
E7. BusinessObject "Identity"
E8. BusinessObject "Explicit Request"
E9. BusinessObject "Consent"
E10. BusinessProcess "Find and retrieve data from data provider" (di dalam E4)
E11. BusinessProcess "Check legitimacy of request" (di dalam E5)
E12. BusinessObject "Data Request"
E13. BusinessProcess "Send response" (di dalam E5)
E14. BusinessObject "Requested Data"

Hubungan:
R1. Assignment dari E1 ke E4
R2. Assignment dari E2 ke E5
R3. Serving dari E4 ke E3
R4. Access dengan accessType=Read dari E4 ke E14
R5. Access dengan accessType=Write dari E10 ke E12
R6. Triggering dari E6 ke E10
R7. Aggregation dari E12 ke E7
R8. Aggregation dari E12 ke E9
R9. Aggregation dari E12 ke E8
R10. Access dengan accessType=Read dari E5 ke E12
R11. Access dengan accessType=Write dari E13 ke E14
