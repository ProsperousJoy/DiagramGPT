Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 23 hubungan.
Judul: Processes interdependencies

Elemen:
E1. BusinessActor "Customer"
E2. BusinessService "Develop contract service"
E3. BusinessService "Order registration service"
E4. BusinessService "Order information service"
E5. BusinessService "Invoicing service"
E6. BusinessService "Delivery service"
E7. BusinessProcess "Develop contract"
E8. BusinessProcess "Register order"
E9. BusinessProcess "Inform customer on order"
E10. BusinessProcess "Invoicing"
E11. BusinessProcess "Shipping"
E12. BusinessService "Customer risk assessment service"
E13. BusinessProcess "Transmit orders"
E14. BusinessActor "DC Benelux"
E15. BusinessActor "HQ"
E16. BusinessProcess "Process DC order"
E17. BusinessActor "Production center"

Hubungan:
R1. Serving dari E3 ke E1
R2. Serving dari E5 ke E1
R3. Serving dari E6 ke E1
R4. Serving dari E4 ke E1
R5. Serving dari E2 ke E1
R6. Realization dari E8 ke E3
R7. Flow dari E8 ke E13
R8. Realization dari E7 ke E2
R9. Flow dari E13 ke E16
R10. Flow dari E13 ke E9
R11. Realization dari E10 ke E5
R12. Realization dari E11 ke E6
R13. Flow dari E16 ke E13
R14. Serving dari E12 ke E8
R15. Serving dari E12 ke E7
R16. Realization dari E9 ke E4
R17. Assignment dari E15 ke E12
R18. Assignment dari E14 ke E7
R19. Assignment dari E14 ke E8
R20. Assignment dari E14 ke E13
R21. Assignment dari E14 ke E10
R22. Assignment dari E14 ke E11
R23. Assignment dari E17 ke E16
