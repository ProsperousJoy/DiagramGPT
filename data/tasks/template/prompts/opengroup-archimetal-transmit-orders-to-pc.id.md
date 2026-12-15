Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: Transmit orders to PC

Elemen:
E1. BusinessRole "DC Benelux"
E2. BusinessProcess "Transmit orders"
E3. BusinessProcess "Create bulk order" (di dalam E2)
E4. BusinessProcess "Transmit to production" (di dalam E2)
E5. BusinessEvent "Day end"
E6. BusinessEvent "Bulk ordrer feedback"
E7. BusinessObject "Order data"
E8. BusinessObject "Bulk order data"

Hubungan:
R1. Triggering dari E3 ke E4
R2. Access dengan accessType=Write dari E3 ke E7
R3. Access dengan accessType=Write dari E3 ke E8
R4. Access dengan accessType=Write dari E4 ke E8
R5. Triggering dari E4 ke E6
R6. Triggering dari E5 ke E2
R7. Association dari E6 ke E8
