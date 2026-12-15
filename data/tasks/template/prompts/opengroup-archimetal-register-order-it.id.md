Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 18 hubungan.
Judul: Register order_IT

Elemen:
E1. BusinessService "Order registration service"
E2. BusinessProcess "Register order"
E3. BusinessProcess "Create order" (di dalam E2)
E4. BusinessProcess "Verify total exposure to customer" (di dalam E2)
E5. BusinessProcess "Accept order" (di dalam E2)
E6. BusinessProcess "Inform customer" (di dalam E2)
E7. BusinessEvent "Customer order"
E8. ApplicationService "Customer order administration service"
E9. ApplicationService "Customer order history information service"
E10. ApplicationComponent "Order management application"
E11. ApplicationService "Shipping order creation service"
E12. ApplicationService "Customer information service"
E13. ApplicationComponent "EAI bus"
E14. ApplicationComponent "Shipping application"
E15. ApplicationComponent "Customer data management application"

Hubungan:
R1. Realization dari E2 ke E1
R2. Triggering dari E3 ke E4
R3. Triggering dari E4 ke E5
R4. Triggering dari E5 ke E6
R5. Triggering dari E7 ke E2
R6. Flow dari E15 ke E13
R7. Realization dari E10 ke E8
R8. Realization dari E10 ke E9
R9. Serving dari E8 ke E6
R10. Serving dari E8 ke E5
R11. Serving dari E12 ke E10
R12. Serving dari E9 ke E4
R13. Flow dari E14 ke E13
R14. Serving dari E11 ke E10
R15. Realization dari E13 ke E11
R16. Flow dari E13 ke E15
R17. Flow dari E13 ke E14
R18. Realization dari E13 ke E12
