Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 16 hubungan.
Judul: Verify total exposure

Elemen:
E1. BusinessRole "HQ"
E2. BusinessProcess "Credit risk assessment"
E3. BusinessRole "DC Benelux"
E4. BusinessService "Customer risk assessment service"
E5. BusinessProcess "Verify total exposure to customer"
E6. BusinessProcess "Analyze exposure" (di dalam E5)
E7. BusinessProcess "Initial assessment" (di dalam E5)
E8. BusinessProcess "Approve credit risk assessment" (di dalam E5)
E9. BusinessProcess "Approve credit" (di dalam E5)
E10. BusinessEvent "New customer order"
E11. BusinessObject "Customer data"
E12. BusinessObject "Customer credit profile"
E13. BusinessObject "Order data"
E14. BusinessObject "Order assessment"
E15. BusinessObject "Credit risk policy"

Hubungan:
R1. Triggering dari E10 ke E5
R2. Triggering dari E7 ke E8
R3. Access dengan accessType=Write dari E7 ke E14
R4. Access dengan accessType=Write dari E7 ke E15
R5. Access dengan accessType=Write dari E9 ke E12
R6. Access dengan accessType=Write dari E9 ke E14
R7. Triggering dari E6 ke E7
R8. Access dengan accessType=Write dari E6 ke E13
R9. Access dengan accessType=Write dari E6 ke E11
R10. Serving dari E8 ke E4
R11. Triggering dari E8 ke E9
R12. Composition dari E13 ke E14
R13. Composition dari E11 ke E12
R14. Realization dari E2 ke E4
R15. Assignment dari E3 ke E5
R16. Assignment dari E1 ke E2
