Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 10 hubungan.
Judul: Business Function View

Elemen:
E1. BusinessRole "Intermediary"
E2. BusinessRole "Customer"
E3. BusinessRole "Insurer"
E4. BusinessFunction "Maintaining Intermediary Relations" (di dalam E3)
E5. BusinessFunction "Maintaining Customer Relations" (di dalam E3)
E6. BusinessFunction "Contracting" (di dalam E3)
E7. BusinessFunction "Claims Handling" (di dalam E3)
E8. BusinessRole "Customer's Bank"
E9. BusinessFunction "Asset Management" (di dalam E3)
E10. BusinessFunction "Financial Handling" (di dalam E3)

Hubungan:
R1. Flow dari E9 ke E10
R2. Flow dari E9 ke E6
R3. Flow dari E7 ke E2
R4. Flow dari E7 ke E5
R5. Flow dari E7 ke E10
R6. Flow dari E6 ke E4
R7. Flow dari E1 ke E4
R8. Flow dari E2 ke E1
R9. Flow dari E2 ke E5
R10. Flow dari E8 ke E10
