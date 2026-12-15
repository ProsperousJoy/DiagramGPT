Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Cust. services

Elemen:
E1. BusinessActor "Customer"
E2. BusinessService "Develop contract service"
E3. BusinessService "Order registration service"
E4. BusinessService "Order information service"
E5. BusinessService "Invoicing service"
E6. BusinessService "Delivery service"
E7. BusinessActor "DC Benelux"
E8. BusinessProcess "Develop contract" (di dalam E7)
E9. BusinessProcess "Register order" (di dalam E7)
E10. BusinessProcess "Inform customer on order" (di dalam E7)
E11. BusinessProcess "Invoicing" (di dalam E7)
E12. BusinessProcess "Shipping" (di dalam E7)

Hubungan:
R1. Realization dari E8 ke E2
R2. Realization dari E9 ke E3
R3. Realization dari E10 ke E4
R4. Realization dari E11 ke E5
R5. Realization dari E12 ke E6
R6. Serving dari E3 ke E1
R7. Serving dari E5 ke E1
R8. Serving dari E6 ke E1
R9. Serving dari E4 ke E1
R10. Serving dari E2 ke E1
