Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 13 hubungan.
Judul: Register order_new

Elemen:
E1. BusinessService "Order registration service"
E2. BusinessActor "DC Benelux"
E3. BusinessProcess "Register order"
E4. BusinessProcess "Create order" (di dalam E3)
E5. BusinessProcess "Verify total exposure to customer" (di dalam E3)
E6. BusinessProcess "Accept order" (di dalam E3)
E7. BusinessEvent "Customer order"
E8. BusinessEvent "Customer order update"
E9. BusinessObject "Product data"
E10. BusinessObject "Order data"
E11. BusinessObject "Customer data"
E12. BusinessObject "Shipping order data"
E13. BusinessObject "Credit risk policy"
E14. BusinessObject "Customer credit profile"
E15. BusinessProcess "Track customer order"

Hubungan:
R1. Realization dari E3 ke E1
R2. Triggering dari E6 ke E8
R3. Access dengan accessType=Write dari E6 ke E12
R4. Access dengan accessType=Write dari E6 ke E10
R5. Access dengan accessType=Write dari E4 ke E11
R6. Triggering dari E4 ke E5
R7. Access dengan accessType=Write dari E4 ke E9
R8. Access dengan accessType=Write dari E5 ke E11
R9. Triggering dari E5 ke E6
R10. Composition dari E11 ke E14
R11. Triggering dari E7 ke E3
R12. Triggering dari E8 ke E15
R13. Assignment dari E2 ke E3
