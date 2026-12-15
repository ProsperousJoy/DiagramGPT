Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 19 hubungan.
Judul: Evaluate credit risk

Elemen:
E1. BusinessService "Customer risk assessment service"
E2. BusinessActor "HQ"
E3. BusinessRole "DC Benelux"
E4. BusinessProcess "Evaluate credit risk"
E5. BusinessEvent "New customer registered"
E6. BusinessProcess "Create customer credit profile" (di dalam E4)
E7. BusinessProcess "Initial profile assessment" (di dalam E4)
E8. BusinessProcess "Approve assessment" (di dalam E4)
E9. BusinessProcess "Approve customer" (di dalam E4)
E10. BusinessProcess "Define credit limit" (di dalam E4)
E11. BusinessProcess "Define payment terms" (di dalam E4)
E12. BusinessObject "Customer data"
E13. BusinessObject "Customer credit profile"
E14. BusinessObject "Assessment"
E15. BusinessObject "Credit risk policy"

Hubungan:
R1. Triggering dari E5 ke E4
R2. Triggering dari E10 ke E11
R3. Access dengan accessType=Write dari E10 ke E15
R4. Access dengan accessType=Write dari E10 ke E13
R5. Triggering dari E8 ke E9
R6. Access dengan accessType=Write dari E11 ke E15
R7. Access dengan accessType=Write dari E11 ke E13
R8. Triggering dari E6 ke E7
R9. Access dengan accessType=Write dari E6 ke E12
R10. Triggering dari E7 ke E8
R11. Access dengan accessType=Write dari E7 ke E14
R12. Access dengan accessType=Write dari E7 ke E15
R13. Triggering dari E9 ke E10
R14. Access dengan accessType=Write dari E9 ke E12
R15. Composition dari E13 ke E14
R16. Composition dari E12 ke E13
R17. Assignment dari E3 ke E4
R18. Serving dari E1 ke E8
R19. Assignment dari E2 ke E1
