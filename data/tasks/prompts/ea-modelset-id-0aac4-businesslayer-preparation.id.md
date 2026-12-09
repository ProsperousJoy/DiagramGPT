Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 3 hubungan.
Judul: BusinessLayer- Preparation

Elemen:
E1. BusinessProcess "Order Preparation Process"
E2. BusinessProcess "Get Order" (di dalam E1)
E3. BusinessProcess "Preparation Planning" (di dalam E1)
E4. BusinessProcess "Preparation" (di dalam E1)
E5. BusinessObject "Order"

Hubungan:
R1. Access dengan accessType=Read dari E2 ke E5
R2. Triggering dari E2 ke E3
R3. Triggering dari E3 ke E4
