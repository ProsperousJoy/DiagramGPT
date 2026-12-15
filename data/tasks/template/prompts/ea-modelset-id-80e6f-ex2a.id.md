Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 9 hubungan.
Judul: ex2a

Elemen:
E1. BusinessActor "Shared Service Center"
E2. BusinessActor "Back Office"
E3. BusinessActor "Front Office"
E4. BusinessFunction "Customer Relations" (di dalam E3)
E5. BusinessFunction "Claims" (di dalam E2)
E6. BusinessFunction "Document Processing" (di dalam E1)
E7. BusinessFunction "Marketing" (di dalam E3)
E8. BusinessFunction "Actuarial" (di dalam E2)
E9. BusinessFunction "Finance" (di dalam E2)
E10. BusinessFunction "Underwriting" (di dalam E2)
E11. BusinessRole "Bank"

Hubungan:
R1. Flow dari E2 ke E6 "5"
R2. Flow dari E8 ke E10 "1a"
R3. Flow dari E8 ke E9 "1b"
R4. Flow dari E8 ke E7 "3"
R5. Flow dari E5 ke E8 "2"
R6. Flow dari E5 ke E9 "4"
R7. Flow dari E9 ke E11 "6"
R8. Flow dari E6 ke E2 "5"
R9. Flow dari E11 ke E9 "6"
