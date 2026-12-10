Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 13 hubungan.
Judul: user-request-interaction

Elemen:
E1. BusinessInteraction "Manage User Request to Retrieve Evidence"
E2. BusinessInteraction "Manage User Consent to Retrieve Personal Data"
E3. BusinessProcess "Request Explicit User Request" (di dalam E1)
E4. BusinessProcess "Provide Explicit Request" (di dalam E1)
E5. BusinessProcess "Record Explicit User Request" (di dalam E1)
E6. BusinessProcess "Request User Consent" (di dalam E2)
E7. BusinessProcess "Provide User Consent" (di dalam E2)
E8. BusinessProcess "Record User Consent" (di dalam E2)
E9. BusinessRole "User"
E10. BusinessRole "Data Consumer"
E11. BusinessFunction "User Request Management" (di dalam E10)
E12. BusinessFunction "User Consent Management" (di dalam E10)
E13. BusinessObject "Explicit User Request"
E14. BusinessObject "User Consent"

Hubungan:
R1. Flow dari E1 ke E2
R2. Flow dari E3 ke E4
R3. Flow dari E4 ke E5
R4. Flow dari E6 ke E7
R5. Flow dari E7 ke E8
R6. Assignment dari E9 ke E7
R7. Assignment dari E9 ke E4
R8. Serving dari E11 ke E3
R9. Serving dari E11 ke E5
R10. Access dengan accessType=ReadWrite dari E11 ke E13
R11. Serving dari E12 ke E6
R12. Serving dari E12 ke E8
R13. Access dengan accessType=ReadWrite dari E12 ke E14
