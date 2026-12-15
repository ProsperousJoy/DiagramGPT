Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 6 hubungan.
Judul: bi-identity-exchange

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessObject "Authentication Request"
E3. BusinessObject "User Identity"
E4. BusinessRole "Identity Provider"
E5. BusinessFunction "User Management" (di dalam E1)
E6. BusinessFunction "User Authentication" (di dalam E4)
E7. BusinessInteraction "Identity Exchange"
E8. BusinessFunction "User Identification" (di dalam E5)
E9. BusinessService "User Authentication Service"

Hubungan:
R1. Composition dari E8 ke E7
R2. Assignment dari E4 ke E9
R3. Realization dari E6 ke E9
R4. Access dengan accessType=Write dari E7 ke E3
R5. Access dengan accessType=Read dari E7 ke E2
R6. Serving dari E9 ke E7
