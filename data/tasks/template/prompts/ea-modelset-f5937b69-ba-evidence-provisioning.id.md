Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: ba-evidence-provisioning

Elemen:
E1. BusinessInteraction "Evidence Exchange"
E2. BusinessObject "User Explicit Request"
E3. BusinessObject "User Identity"
E4. BusinessObject "Evidence"
E5. BusinessFunction "Evidence Provisioning"
E6. BusinessFunction "Legal Control" (di dalam E5)
E7. BusinessFunction "User Authorization" (di dalam E5)
E8. BusinessFunction "Evidence Extraction" (di dalam E5)
E9. BusinessFunction "Evidence Transmission" (di dalam E5)

Hubungan:
R1. Access dengan accessType=Read dari E7 ke E3
R2. Access dengan accessType=Write dari E8 ke E4
R3. Access dengan accessType=Read dari E8 ke E3
R4. Access dengan accessType=Read dari E6 ke E2
R5. Access dengan accessType=Read dari E9 ke E4
R6. Composition dari E9 ke E1
R7. Access dengan accessType=ReadWrite dari E1 ke E4
