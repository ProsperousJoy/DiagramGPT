Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 15 hubungan.
Judul: Using eDelivery for information exchange

Elemen:
E1. BusinessRole "User"
E2. BusinessProcess "Execute Public Service"
E3. BusinessProcess "Provide data"
E4. BusinessProcess "Find and retrieve evidence from data provider" (di dalam E2)
E5. BusinessRole "Data Consumer"
E6. BusinessObject "Evidence Request"
E7. BusinessRole "Data Provider"
E8. BusinessRole "Access Point Provider (DC)"
E9. BusinessService "eDelivery Service"
E10. BusinessObject "AS4 Message"
E11. BusinessService "eDelivery Service"
E12. BusinessRole "Access Point Provider (DP)"

Hubungan:
R1. Assignment dari E5 ke E2
R2. Assignment dari E7 ke E3
R3. Serving dari E2 ke E1
R4. Access dengan accessType=Write dari E4 ke E6
R5. Flow dari E4 ke E9
R6. Serving dari E9 ke E4
R7. Access dengan accessType=Write dari E9 ke E10
R8. Flow dari E9 ke E11
R9. Assignment dari E8 ke E9
R10. Access dengan accessType=Read dari E11 ke E10
R11. Triggering dari E11 ke E3
R12. Flow dari E11 ke E3
R13. Assignment dari E12 ke E11
R14. Access dengan accessType=Read dari E3 ke E6
R15. Aggregation dari E10 ke E6
