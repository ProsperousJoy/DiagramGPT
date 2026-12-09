Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 10 hubungan.
Judul: identification-interaction

Elemen:
E1. BusinessInteraction "Identify and Authenticate User"
E2. BusinessProcess "Record User Identity" (di dalam E1)
E3. BusinessProcess "Request User Identity" (di dalam E1)
E4. BusinessProcess "Identify User" (di dalam E1)
E5. BusinessProcess "Provide Identity Claim" (di dalam E1)
E6. BusinessProcess "Authenticate User Identity" (di dalam E1)
E7. BusinessRole "Identity Provider"
E8. BusinessRole "User"
E9. BusinessRole "Data Consumer"
E10. BusinessFunction "electronic Identification" (di dalam E7)
E11. BusinessFunction "Identification" (di dalam E8)
E12. BusinessFunction "User Identity Management" (di dalam E9)
E13. BusinessFunction "Authentication" (di dalam E7)
E14. BusinessObject "User Identity"

Hubungan:
R1. Flow dari E4 ke E5
R2. Flow dari E5 ke E6
R3. Flow dari E6 ke E2
R4. Flow dari E3 ke E4
R5. Serving dari E11 ke E5
R6. Serving dari E10 ke E4
R7. Serving dari E10 ke E6
R8. Serving dari E12 ke E2
R9. Serving dari E12 ke E3
R10. Access dengan accessType=Write dari E12 ke E14
