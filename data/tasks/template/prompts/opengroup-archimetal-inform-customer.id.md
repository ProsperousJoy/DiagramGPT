Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 9 hubungan.
Judul: Inform customer

Elemen:
E1. BusinessService "Order information service"
E2. BusinessProcess "Inform customer on order"
E3. BusinessEvent "Bulk ordrer feedback"
E4. BusinessRole "DC Benelux"
E5. BusinessProcess "Update customer order" (di dalam E2)
E6. BusinessProcess "Inform customer" (di dalam E2)
E7. BusinessObject "Bulk order data"
E8. BusinessObject "Order data"
E9. BusinessObject "Customer data"

Hubungan:
R1. Triggering dari E3 ke E2
R2. Association dari E3 ke E7
R3. Realization dari E2 ke E1
R4. Triggering dari E5 ke E6
R5. Access dengan accessType=Write dari E5 ke E8
R6. Access dengan accessType=Write dari E5 ke E7
R7. Access dengan accessType=Write dari E6 ke E8
R8. Access dengan accessType=Write dari E6 ke E9
R9. Assignment dari E4 ke E2
