Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 6 hubungan.
Judul: Evaluate credit risk_new

Elemen:
E1. BusinessRole "HQ"
E2. BusinessService "HQ customer assessment service"
E3. BusinessProcess "Evaluate credit risk"
E4. BusinessProcess "Create customer credit profile" (di dalam E3)
E5. BusinessProcess "Initial assessment" (di dalam E3)
E6. BusinessProcess "Approve customer" (di dalam E3)
E7. BusinessProcess "Define credit limit" (di dalam E3)
E8. BusinessProcess "Define payment terms" (di dalam E3)
E9. BusinessEvent "New customer registered"
E10. BusinessObject "Customer data"
E11. BusinessObject "Customer credit profile"
E12. BusinessObject "Credit risk policy"
E13. BusinessObject "Assessment"

Hubungan:
R1. Triggering dari E9 ke E3
R2. Access dengan accessType=Write dari E3 ke E13
R3. Access dengan accessType=Read dari E3 ke E12
R4. Access dengan accessType=Write dari E3 ke E10
R5. Access dengan accessType=Write dari E3 ke E11
R6. Composition dari E10 ke E11
