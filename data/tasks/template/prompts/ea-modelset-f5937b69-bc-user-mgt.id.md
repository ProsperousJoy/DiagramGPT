Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: bc-user-mgt

Elemen:
E1. BusinessFunction "User Management"
E2. BusinessFunction "User Identification" (di dalam E1)
E3. BusinessFunction "Consent Collection" (di dalam E1)
E4. BusinessFunction "User Approval" (di dalam E1)
E5. BusinessObject "User Identity"
E6. BusinessObject "User Explicit Request"
E7. BusinessObject "Evidence"
E8. BusinessObject "User Approval"
E9. BusinessInteraction "Identity Exchange"

Hubungan:
R1. Access dengan accessType=Write dari E2 ke E5
R2. Composition dari E2 ke E9
R3. Access dengan accessType=Write dari E3 ke E6
R4. Access dengan accessType=Read dari E3 ke E7
R5. Access dengan accessType=Write dari E4 ke E8
R6. Access dengan accessType=Read dari E4 ke E7
R7. Access dengan accessType=Write dari E9 ke E5
