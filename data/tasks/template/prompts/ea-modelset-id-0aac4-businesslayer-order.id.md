Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: BusinessLayer-Order

Elemen:
E1. BusinessProcess "Handle Hospital Meal Order Process"
E2. BusinessProcess "Filter for current patient" (di dalam E1)
E3. BusinessProcess "Start the meal order" (di dalam E1)
E4. BusinessProcess "Get offered menu" (di dalam E1)
E5. BusinessProcess "Order Submission Process" (di dalam E1)
E6. BusinessObject "Order"

Hubungan:
R1. Triggering dari E3 ke E4
R2. Triggering dari E2 ke E5
R3. Access dengan accessType=Write dari E5 ke E6
R4. Triggering dari E4 ke E2
