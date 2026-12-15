Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: Transmit orders to PC

Elemen:
E1. BusinessRole "DC Benelux"
E2. BusinessProcess "Transmit orders"
E3. BusinessProcess "Create bulk order" (di dalam E2)
E4. BusinessProcess "Transmit to production" (di dalam E2)
E5. BusinessEvent "Day end"
E6. BusinessEvent "Bulk order feedback"
E7. BusinessObject "Order data"
E8. BusinessObject "Bulk order data"

Hubungan:
R1. Access dengan accessType=Write dari E4 ke E8
R2. Triggering dari E4 ke E6
R3. Triggering dari E3 ke E4
R4. Access dengan accessType=Write dari E3 ke E7
R5. Access dengan accessType=Write dari E3 ke E8
R6. Association dari E6 ke E8
R7. Triggering dari E5 ke E2
