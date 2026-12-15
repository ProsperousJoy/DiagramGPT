Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 21 hubungan.
Judul: Process DCorders_IT

Elemen:
E1. BusinessProcess "Process DC order"
E2. BusinessProcess "Create shipping order" (di dalam E1)
E3. BusinessProcess "Register DC order" (di dalam E1)
E4. BusinessProcess "Check availability" (di dalam E1)
E5. BusinessProcess "Create production order" (di dalam E1)
E6. BusinessProcess "Update DC order" (di dalam E1)
E7. BusinessProcess "Inform DCs" (di dalam E1)
E8. ApplicationService "DC orders registration service"
E9. ApplicationService "DC order administratoin service"
E10. ApplicationService "DC orders statuses service"
E11. ApplicationComponent "DC order management"
E12. ApplicationService "Production order creation service"
E13. ApplicationService "Shipping order creation service"
E14. ApplicationService "Product availability consultation"
E15. ApplicationService "Distributor information service"
E16. ApplicationComponent "EAI bus"

Hubungan:
R1. Triggering dari E3 ke E4
R2. Triggering dari E2 ke E6
R3. Triggering dari E5 ke E2
R4. Triggering dari E6 ke E7
R5. Serving dari E9 ke E6
R6. Serving dari E9 ke E4
R7. Serving dari E9 ke E5
R8. Serving dari E9 ke E2
R9. Serving dari E10 ke E7
R10. Serving dari E12 ke E11
R11. Serving dari E13 ke E11
R12. Serving dari E14 ke E11
R13. Serving dari E15 ke E11
R14. Serving dari E8 ke E3
R15. Realization dari E11 ke E10
R16. Realization dari E11 ke E9
R17. Realization dari E11 ke E8
R18. Realization dari E16 ke E13
R19. Realization dari E16 ke E15
R20. Realization dari E16 ke E12
R21. Realization dari E16 ke E14
