Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 10 hubungan.
Judul: Cust. services

Elemen:
E1. BusinessActor "Customer"
E2. BusinessService "Order information service"
E3. BusinessService "Develop contract service"
E4. BusinessService "Order registration service"
E5. BusinessService "Invoicing service"
E6. BusinessService "Delivery service"
E7. BusinessActor "DC Benelux"
E8. BusinessProcess "Develop contract" (di dalam E7)
E9. BusinessProcess "Register order" (di dalam E7)
E10. BusinessProcess "Inform customer on order" (di dalam E7)
E11. BusinessProcess "Invoicing" (di dalam E7)
E12. BusinessProcess "Shipping" (di dalam E7)

Hubungan:
R1. Serving dari E4 ke E1
R2. Serving dari E5 ke E1
R3. Serving dari E6 ke E1
R4. Serving dari E2 ke E1
R5. Serving dari E3 ke E1
R6. Realization dari E9 ke E4
R7. Realization dari E8 ke E3
R8. Realization dari E11 ke E5
R9. Realization dari E12 ke E6
R10. Realization dari E10 ke E2
