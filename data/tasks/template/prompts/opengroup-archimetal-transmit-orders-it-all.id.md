Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 18 hubungan.
Judul: Transmit orders_IT_all

Elemen:
E1. BusinessProcess "Transmit orders"
E2. BusinessProcess "Create bulk order" (di dalam E1)
E3. BusinessEvent "Day end"
E4. BusinessProcess "Transmit to production" (di dalam E1)
E5. BusinessRole "DC Benelux"
E6. ApplicationService "Bulk order creation service"
E7. ApplicationService "Bulk order transmission service"
E8. ApplicationComponent "Order management application"
E9. ApplicationComponent "EAI bus"
E10. ApplicationComponent "DC order management"
E11. ApplicationService "DC orders statuses service"
E12. ApplicationService "DC orders registration service"
E13. BusinessProcess "Process DC order"
E14. BusinessProcess "Register DC order" (di dalam E13)
E15. BusinessProcess "Check availability" (di dalam E13)
E16. BusinessProcess "Create production order" (di dalam E13)
E17. BusinessProcess "Create shipping order" (di dalam E13)
E18. BusinessProcess "Update DC order" (di dalam E13)
E19. BusinessProcess "Inform DCs" (di dalam E13)
E20. BusinessRole "PC"

Hubungan:
R1. Triggering dari E2 ke E4
R2. Serving dari E7 ke E4
R3. Realization dari E8 ke E6
R4. Realization dari E8 ke E7
R5. Flow dari E8 ke E9
R6. Serving dari E6 ke E2
R7. Triggering dari E14 ke E15
R8. Triggering dari E16 ke E17
R9. Triggering dari E17 ke E18
R10. Triggering dari E18 ke E19
R11. Serving dari E12 ke E14
R12. Serving dari E11 ke E19
R13. Realization dari E10 ke E12
R14. Realization dari E10 ke E11
R15. Flow dari E10 ke E9
R16. Triggering dari E3 ke E1
R17. Flow dari E9 ke E10
R18. Flow dari E9 ke E8
