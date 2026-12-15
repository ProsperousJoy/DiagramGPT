Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 7 hubungan.
Judul: review-process-interaction

Elemen:
E1. BusinessInteraction "Review and Process Evidence"
E2. BusinessProcess "Request User Review" (di dalam E1)
E3. BusinessProcess "Review Evidence" (di dalam E1)
E4. BusinessProcess "Process Evidence" (di dalam E1)
E5. BusinessFunction "User Review Management"
E6. BusinessRole "User"
E7. BusinessFunction "Procedure Delivery"
E8. BusinessRole "Data Consumer"

Hubungan:
R1. Flow dari E2 ke E3
R2. Flow dari E3 ke E4
R3. Serving dari E5 ke E2
R4. Serving dari E7 ke E4
R5. Assignment dari E8 ke E5
R6. Assignment dari E8 ke E7
R7. Assignment dari E6 ke E3
