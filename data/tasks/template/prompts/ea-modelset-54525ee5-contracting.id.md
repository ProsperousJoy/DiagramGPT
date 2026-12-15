Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 16 hubungan.
Judul: Contracting

Elemen:
E1. BusinessService "Develop contract service"
E2. BusinessRole "DC Benelux"
E3. BusinessProcess "Develop contract"
E4. BusinessProcess "Register customer" (di dalam E3)
E5. BusinessProcess "Evaluate credit risk" (di dalam E3)
E6. BusinessProcess "Define pricing policy" (di dalam E3)
E7. BusinessProcess "Accept proposal" (di dalam E3)
E8. BusinessProcess "Send to customer" (di dalam E3)
E9. BusinessEvent "Inquiry"
E10. BusinessObject "Credit risk policy"
E11. BusinessObject "Contract data"
E12. BusinessObject "Customer credit profile"
E13. BusinessObject "Customer data"
E14. BusinessObject "Pricing policy"
E15. Representation "Contract"

Hubungan:
R1. Realization dari E3 ke E1
R2. Triggering dari E4 ke E5
R3. Access dengan accessType=Write dari E4 ke E13
R4. Access dengan accessType=Read dari E5 ke E10
R5. Triggering dari E5 ke E6
R6. Access dengan accessType=Write dari E5 ke E12
R7. Access dengan accessType=Read dari E6 ke E14
R8. Triggering dari E6 ke E7
R9. Access dengan accessType=Write dari E6 ke E13
R10. Triggering dari E7 ke E8
R11. Access dengan accessType=Read dari E7 ke E13
R12. Access dengan accessType=Write dari E8 ke E11
R13. Access dengan accessType=Read dari E8 ke E13
R14. Triggering dari E9 ke E3
R15. Realization dari E15 ke E11
R16. Composition dari E13 ke E12
