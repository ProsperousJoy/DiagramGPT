Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 13 hubungan.
Judul: DC process (explicit req => consent)

Elemen:
E1. BusinessRole "User"
E2. BusinessProcess "Execute Public Service"
E3. BusinessRole "Data Consumer"
E4. BusinessEvent "Need for evidence" (di dalam E2)
E5. BusinessProcess "Authenticate user" (di dalam E2)
E6. BusinessProcess "Ask user for confirmation of evidence retrieval from other authority" (di dalam E2)
E7. BusinessProcess "Find and retrieve evidence from data provider" (di dalam E2)
E8. AndJunction "Junction" (di dalam E2)
E9. AndJunction "Junction" (di dalam E2)
E10. BusinessObject "Explicit Request"
E11. BusinessObject "Evidence Request"
E12. BusinessObject "Identity attributes"

Hubungan:
R1. Assignment dari E3 ke E2
R2. Serving dari E2 ke E1
R3. Access dengan accessType=Write dari E6 ke E10
R4. Triggering dari E6 ke E9
R5. Access dengan accessType=Write dari E7 ke E11
R6. Triggering dari E4 ke E5
R7. Access dengan accessType=Write dari E5 ke E12
R8. Triggering dari E5 ke E8
R9. Triggering dari E8 ke E6
R10. Triggering dari E8 ke E9
R11. Triggering dari E9 ke E7
R12. Aggregation dari E11 ke E10
R13. Aggregation dari E11 ke E12
