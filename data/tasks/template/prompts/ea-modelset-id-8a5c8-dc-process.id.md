Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 16 hubungan.
Judul: DC process

Elemen:
E1. BusinessRole "User"
E2. BusinessProcess "Execute Public Service"
E3. BusinessRole "Data Consumer"
E4. BusinessEvent "Need for data already provided to data provider" (di dalam E2)
E5. BusinessProcess "Authenticate user" (di dalam E2)
E6. BusinessProcess "Ask for data retrieval from other authority" (di dalam E2)
E7. BusinessProcess "Ask for consent to retrieve personal data" (di dalam E2)
E8. BusinessProcess "Find and retrieve data from data provider" (di dalam E2)
E9. AndJunction "Junction" (di dalam E2)
E10. AndJunction "Junction" (di dalam E2)
E11. BusinessObject "Identity"
E12. BusinessObject "Explicit Request"
E13. BusinessObject "Consent"
E14. BusinessObject "Data Request"

Hubungan:
R1. Assignment dari E3 ke E2
R2. Serving dari E2 ke E1
R3. Triggering dari E6 ke E9
R4. Access dengan accessType=Write dari E6 ke E12
R5. Triggering dari E9 ke E7
R6. Triggering dari E9 ke E10
R7. Triggering dari E7 ke E10
R8. Access dengan accessType=Write dari E7 ke E13
R9. Triggering dari E10 ke E8
R10. Access dengan accessType=Write dari E8 ke E14
R11. Triggering dari E4 ke E5
R12. Triggering dari E5 ke E6
R13. Access dengan accessType=Write dari E5 ke E11
R14. Aggregation dari E14 ke E13
R15. Aggregation dari E14 ke E12
R16. Aggregation dari E14 ke E11
