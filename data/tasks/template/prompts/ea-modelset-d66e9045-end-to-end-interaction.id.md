Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 23 hubungan.
Judul: end-to-end-interaction

Elemen:
E1. BusinessService "Cross-Border Public eService"
E2. BusinessRole "Public Service Provider"
E3. BusinessInteraction "Cross-Border Public eService Delivery"
E4. BusinessInteraction "Identify and Authenticate User" (di dalam E3)
E5. BusinessInteraction "Manage User Request to Retrieve Evidence" (di dalam E3)
E6. BusinessInteraction "Manage User Consent to Retrieve Personal Data" (di dalam E3)
E7. BusinessInteraction "Find and Retrieve Evidence" (di dalam E3)
E8. BusinessInteraction "Review and Process Evidence" (di dalam E3)
E9. BusinessRole "Identity Provider"
E10. BusinessRole "User"
E11. BusinessRole "Data Consumer"
E12. BusinessRole "Data Provider"
E13. BusinessActor "MS-B IdP Organisation"
E14. BusinessActor "Legal Entity"
E15. BusinessActor "Competent Authority"

Hubungan:
R1. Assignment dari E11 ke E5
R2. Assignment dari E11 ke E6
R3. Assignment dari E11 ke E7
R4. Assignment dari E11 ke E8
R5. Assignment dari E11 ke E4
R6. Assignment dari E12 ke E7
R7. Assignment dari E10 ke E4
R8. Assignment dari E10 ke E5
R9. Assignment dari E10 ke E6
R10. Assignment dari E10 ke E8
R11. Assignment dari E9 ke E4
R12. Serving dari E1 ke E10
R13. Realization dari E3 ke E1
R14. Flow dari E4 ke E5
R15. Flow dari E5 ke E6
R16. Flow dari E6 ke E7
R17. Flow dari E7 ke E8
R18. Assignment dari E15 ke E11
R19. Assignment dari E15 ke E12
R20. Assignment dari E15 ke E2
R21. Assignment dari E14 ke E10
R22. Assignment dari E13 ke E9
R23. Assignment dari E2 ke E1
