Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 8 hubungan.
Judul: BusinessLayer

Elemen:
E1. BusinessActor "Hospital"
E2. BusinessRole "Healthcare Worker"
E3. BusinessService "Meal order submission Service"
E4. BusinessInterface "WebApp"
E5. BusinessFunction "Handling Hospital Catering"
E6. BusinessProcess "Handling Hospital Catering"
E7. BusinessEvent "Hospital Requests New Order"
E8. BusinessProcess "Handle Hospital Meal Order Process" (di dalam E6)
E9. BusinessProcess "Order Preparation Process" (di dalam E6)

Hubungan:
R1. Assignment dari E4 ke E3
R2. Serving dari E3 ke E2
R3. Serving dari E7 ke E8
R4. Serving dari E5 ke E1
R5. Composition dari E5 ke E6
R6. Assignment dari E1 ke E2
R7. Realization dari E8 ke E3
R8. Triggering dari E8 ke E9
