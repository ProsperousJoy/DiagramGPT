Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 20 hubungan.
Judul: Contracting_new

Elemen:
E1. BusinessService "Customer risk assessment service"
E2. BusinessService "Develop contract service"
E3. BusinessActor "HQ"
E4. BusinessActor "DC Benelux"
E5. BusinessService "Customer approval service"
E6. BusinessProcess "Develop contract"
E7. BusinessProcess "Register customer" (di dalam E6)
E8. BusinessProcess "Approve customer data" (di dalam E6)
E9. BusinessProcess "Evaluate credit risk" (di dalam E6)
E10. BusinessProcess "Define pricing policy" (di dalam E6)
E11. BusinessProcess "Accept proposal" (di dalam E6)
E12. BusinessProcess "Send to customer" (di dalam E6)
E13. BusinessEvent "Inquiry"
E14. BusinessObject "Credit risk policy"
E15. BusinessObject "Customer data"
E16. BusinessObject "Customer credit profile"
E17. BusinessObject "Pricing policy"
E18. BusinessObject "Contract data"
E19. Representation "Contract"

Hubungan:
R1. Realization dari E6 ke E2
R2. Triggering dari E7 ke E8
R3. Access dengan accessType=Read dari E10 ke E17
R4. Triggering dari E10 ke E11
R5. Access dengan accessType=Write dari E10 ke E15
R6. Triggering dari E11 ke E12
R7. Access dengan accessType=Read dari E11 ke E15
R8. Access dengan accessType=Write dari E12 ke E18
R9. Triggering dari E8 ke E9
R10. Access dengan accessType=Write dari E8 ke E15
R11. Triggering dari E9 ke E10
R12. Access dengan accessType=Write dari E9 ke E16
R13. Realization dari E19 ke E18
R14. Triggering dari E13 ke E6
R15. Composition dari E15 ke E16
R16. Serving dari E5 ke E8
R17. Serving dari E1 ke E9
R18. Assignment dari E4 ke E6
R19. Assignment dari E3 ke E5
R20. Assignment dari E3 ke E1
