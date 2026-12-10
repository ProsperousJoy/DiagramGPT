Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 12 elemen dan 4 hubungan.
Judul: Cust. services_new

Elemen:
E1. BusinessRole "Customer"
E2. BusinessService "Develop contract service"
E3. BusinessService "Order registration service"
E4. BusinessService "Order information service"
E5. BusinessService "Invoicing service"
E6. BusinessService "Delivery service"
E7. BusinessProcess "Shipping"
E8. BusinessProcess "Develop contract"
E9. BusinessProcess "Register order"
E10. BusinessProcess "Transmit orders"
E11. BusinessProcess "Invoicing"
E12. BusinessRole "DC Benelux"

Hubungan:
R1. Realization dari E9 ke E3
R2. Realization dari E8 ke E2
R3. Realization dari E11 ke E5
R4. Realization dari E7 ke E6
