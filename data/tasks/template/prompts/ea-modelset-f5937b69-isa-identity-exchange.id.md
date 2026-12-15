Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 12 hubungan.
Judul: isa-identity-exchange

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessFunction "User Management"
E3. BusinessInteraction "Identity Exchange"
E4. BusinessFunction "User Identification" (di dalam E2)
E5. BusinessService "User Authentication Service"
E6. BusinessRole "Identity Provider"
E7. ApplicationComponent "TOOP User Management"
E8. ApplicationComponent "eIDAS eID"
E9. ApplicationFunction "User Identification" (di dalam E7)
E10. ApplicationService "Legal Entity Authentication"
E11. ApplicationFunction "Authentication Provision" (di dalam E8)
E12. ApplicationFunction "Attribute Provision" (di dalam E8)
E13. ApplicationComponent "eIDAS Node" (di dalam E8)
E14. ApplicationInterface "Legal Entity Authentication Interface"

Hubungan:
R1. Assignment dari E1 ke E2
R2. Assignment dari E6 ke E5
R3. Composition dari E4 ke E3
R4. Serving dari E5 ke E3
R5. Realization dari E10 ke E5
R6. Serving dari E10 ke E9
R7. Realization dari E11 ke E10
R8. Assignment dari E13 ke E11
R9. Composition dari E13 ke E14
R10. Assignment dari E13 ke E12
R11. Assignment dari E14 ke E10
R12. Serving dari E9 ke E4
