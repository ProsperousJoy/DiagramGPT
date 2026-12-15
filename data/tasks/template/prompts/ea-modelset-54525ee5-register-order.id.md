Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 14 hubungan.
Judul: Register order

Elemen:
E1. BusinessRole "DC Benelux"
E2. BusinessService "Order registration service"
E3. BusinessProcess "Register order"
E4. BusinessProcess "Create order" (di dalam E3)
E5. BusinessProcess "Verify total exposure to customer" (di dalam E3)
E6. BusinessProcess "Accept order" (di dalam E3)
E7. BusinessProcess "Inform customer" (di dalam E3)
E8. BusinessEvent "Customer order"
E9. BusinessObject "Product data"
E10. BusinessObject "Order data"
E11. BusinessObject "Customer data"
E12. BusinessObject "Shipping order data"
E13. BusinessObject "Credit risk policy"
E14. BusinessObject "Customer credit profile"

Hubungan:
R1. Realization dari E3 ke E2
R2. Triggering dari E6 ke E7
R3. Access dengan accessType=Write dari E6 ke E12
R4. Access dengan accessType=Write dari E6 ke E10
R5. Access dengan accessType=Write dari E4 ke E11
R6. Triggering dari E4 ke E5
R7. Access dengan accessType=Write dari E4 ke E9
R8. Access dengan accessType=Write dari E7 ke E11
R9. Access dengan accessType=Write dari E5 ke E11
R10. Triggering dari E5 ke E6
R11. Access dengan accessType=Write dari E5 ke E13
R12. Access dengan accessType=Write dari E5 ke E10
R13. Composition dari E11 ke E14
R14. Triggering dari E8 ke E3
