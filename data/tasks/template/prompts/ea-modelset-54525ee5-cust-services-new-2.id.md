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
R1. Assignment dari E12 ke E9
R2. Assignment dari E12 ke E7
R3. Assignment dari E12 ke E10
R4. Assignment dari E12 ke E8
R5. Assignment dari E13 ke E11
R6. Realization dari E8 ke E3
R7. Realization dari E9 ke E4
R8. Realization dari E10 ke E5
R9. Realization dari E7 ke E2
R10. Serving dari E3 ke E1
R11. Serving dari E4 ke E1
R12. Serving dari E5 ke E1
R13. Serving dari E6 ke E1
R14. Serving dari E2 ke E1
R15. Realization dari E11 ke E6
