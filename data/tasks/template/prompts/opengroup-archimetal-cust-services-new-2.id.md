Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 15 hubungan.
Judul: Cust. services_new

Elemen:
E1. BusinessActor "Customer"
E2. BusinessService "Develop contract service"
E3. BusinessService "Order registration service"
E4. BusinessService "Invoicing service"
E5. BusinessService "Delivery service"
E6. BusinessService "Order information service"
E7. BusinessProcess "Develop contract"
E8. BusinessProcess "Register order"
E9. BusinessProcess "Invoicing"
E10. BusinessProcess "Shipping"
E11. BusinessProcess "Track customer order"
E12. BusinessActor "DC Benelux"
E13. BusinessActor "HQ"

Hubungan:
R1. Realization dari E8 ke E3
R2. Realization dari E9 ke E4
R3. Realization dari E10 ke E5
R4. Realization dari E7 ke E2
R5. Serving dari E3 ke E1
R6. Serving dari E4 ke E1
R7. Serving dari E5 ke E1
R8. Serving dari E6 ke E1
R9. Serving dari E2 ke E1
R10. Realization dari E11 ke E6
R11. Assignment dari E12 ke E7
R12. Assignment dari E12 ke E8
R13. Assignment dari E12 ke E9
R14. Assignment dari E12 ke E10
R15. Assignment dari E13 ke E11
