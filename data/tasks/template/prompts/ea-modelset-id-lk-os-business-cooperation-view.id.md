Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 17 hubungan.
Judul: Business Cooperation View

Elemen:
E1. BusinessRole "Customer"
E2. BusinessService "Customer Information Service"
E3. BusinessService "Claim Registration Service"
E4. BusinessService "Claims Payment Service"
E5. BusinessProcess "Handle Claim"
E6. BusinessProcess "Register" (di dalam E5)
E7. BusinessProcess "Accept" (di dalam E5)
E8. BusinessProcess "Valuate" (di dalam E5)
E9. BusinessProcess "Pay" (di dalam E5)
E10. BusinessService "Insurance Application Service"
E11. BusinessProcess "Close Contract"
E12. BusinessInteraction "Formalise Request" (di dalam E11)
E13. BusinessProcess "Create Contract" (di dalam E11)
E14. BusinessInteraction "Check and Sign Contract" (di dalam E11)
E15. ApplicationService "Claim InfoServ"
E16. ApplicationService "CIS"
E17. ApplicationService "Policy Creation Service"

Hubungan:
R1. Realization dari E11 ke E10
R2. Triggering dari E12 ke E13
R3. Triggering dari E13 ke E14
R4. Triggering dari E8 ke E9
R5. Triggering dari E7 ke E8
R6. Realization dari E7 ke E2
R7. Realization dari E9 ke E4
R8. Triggering dari E6 ke E7
R9. Realization dari E6 ke E3
R10. Serving dari E16 ke E13
R11. Serving dari E17 ke E14
R12. Serving dari E15 ke E12
R13. Serving dari E3 ke E1
R14. Serving dari E2 ke E1
R15. Serving dari E10 ke E6
R16. Serving dari E10 ke E1
R17. Serving dari E4 ke E1
