Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 24 hubungan.
Judul: 09 Inter-Dependencies between Key Sales Processes in DC Benelux, PC, and HQ

Elemen:
E1. BusinessActor "Customer"
E2. BusinessService "Develop Contract Service"
E3. BusinessService "Order Registration Service"
E4. BusinessService "Order Information Service"
E5. BusinessService "Invoicing Service"
E6. BusinessService "Delivery Service"
E7. BusinessProcess "Develop Contract"
E8. BusinessProcess "Register Order"
E9. BusinessProcess "Inform Customer on Order"
E10. BusinessProcess "Invoicing"
E11. BusinessProcess "Shipping"
E12. BusinessService "Customer Risk Assessment Service"
E13. BusinessProcess "Transmit Orders"
E14. BusinessActor "DC Benelux (Belgium)"
E15. BusinessActor "HQ (Luxembourg)"
E16. BusinessProcess "Process DC Order"
E17. BusinessActor "Production Center"

Hubungan:
R1. Serving dari E6 ke E1
R2. Serving dari E2 ke E1
R3. Serving dari E5 ke E1
R4. Serving dari E4 ke E1
R5. Serving dari E3 ke E1
R6. Realization dari E7 ke E2
R7. Realization dari E9 ke E4
R8. Realization dari E10 ke E5
R9. Realization dari E8 ke E3
R10. Flow dari E8 ke E13
R11. Realization dari E11 ke E6
R12. Serving dari E12 ke E7
R13. Serving dari E12 ke E8
R14. Assignment dari E15 ke E12
R15. Assignment dari E14 ke E8
R16. Assignment dari E14 ke E11
R17. Assignment dari E14 ke E7
R18. Assignment dari E14 ke E10
R19. Assignment dari E14 ke E9
R20. Assignment dari E14 ke E13
R21. Flow dari E13 ke E9
R22. Flow dari E13 ke E16
R23. Flow dari E16 ke E13
R24. Assignment dari E17 ke E16
