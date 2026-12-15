Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 16 hubungan.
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
E9. BusinessProcess "Track customer order"
E10. BusinessProcess "Invoicing"
E11. BusinessProcess "Shipping"
E12. BusinessService "Customer risk assessment service"
E13. BusinessActor "HQ"
E14. BusinessProcess "Process customer order"
E15. BusinessActor "Production center"

Hubungan:
R1. Serving dari E4 ke E1
R2. Assignment dari E13 ke E12
R3. Assignment dari E13 ke E9
R4. Assignment dari E15 ke E14
R5. Serving dari E3 ke E1
R6. Serving dari E5 ke E1
R7. Serving dari E6 ke E1
R8. Serving dari E2 ke E1
R9. Realization dari E7 ke E2
R10. Realization dari E10 ke E5
R11. Realization dari E11 ke E6
R12. Flow dari E14 ke E9
R13. Realization dari E8 ke E3
R14. Triggering dari E8 ke E14
R15. Flow dari E8 ke E9
R16. Realization dari E9 ke E4
