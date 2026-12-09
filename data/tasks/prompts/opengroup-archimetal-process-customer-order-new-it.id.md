Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 22 hubungan.
Judul: Process customer order_new_IT

Elemen:
E1. BusinessProcess "Process customer order"
E2. BusinessEvent "Customer order registered"
E3. BusinessProcess "Check availability" (di dalam E1)
E4. BusinessProcess "Create production order" (di dalam E1)
E5. BusinessProcess "Create shipping order" (di dalam E1)
E6. BusinessProcess "Update customer order" (di dalam E1)
E7. BusinessActor "Production center"
E8. ApplicationService "Product availability consultation"
E9. ApplicationService "Customer order administration service"
E10. ApplicationService "Production order creation service"
E11. ApplicationService "Shipping order creation service"
E12. ApplicationComponent "ERP application"
E13. ApplicationComponent "CRM system"
E14. ApplicationComponent "EAI bus"
E15. ApplicationComponent "Distributors management"
E16. ApplicationComponent "DC Shipping application"

Hubungan:
R1. Realization dari E13 ke E9
R2. Flow dari E13 ke E14
R3. Serving dari E10 ke E4
R4. Flow dari E16 ke E14
R5. Serving dari E11 ke E5
R6. Serving dari E8 ke E3
R7. Serving dari E9 ke E6
R8. Serving dari E9 ke E4
R9. Realization dari E12 ke E8
R10. Realization dari E12 ke E10
R11. Flow dari E12 ke E14
R12. Triggering dari E2 ke E1
R13. Flow dari E15 ke E14
R14. Triggering dari E3 ke E4
R15. Triggering dari E4 ke E5
R16. Triggering dari E5 ke E6
R17. Flow dari E14 ke E16
R18. Flow dari E14 ke E13
R19. Flow dari E14 ke E15
R20. Realization dari E14 ke E11
R21. Flow dari E14 ke E12
R22. Assignment dari E7 ke E1
