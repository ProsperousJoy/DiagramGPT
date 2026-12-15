Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 5 hubungan.
Judul: bi-evidence-exchange

Elemen:
E1. BusinessRole "Data Provider"
E2. BusinessObject "Evidence"
E3. BusinessRole "Data Consumer"
E4. BusinessFunction "Evidence Provisioning" (di dalam E1)
E5. BusinessFunction "Evidence Transmission" (di dalam E4)
E6. BusinessInteraction "Evidence Exchange"
E7. BusinessFunction "Evidence Processing" (di dalam E3)
E8. BusinessService "Evidence Processing"

Hubungan:
R1. Composition dari E5 ke E6
R2. Access dengan accessType=ReadWrite dari E6 ke E2
R3. Assignment dari E3 ke E8
R4. Realization dari E7 ke E8
R5. Serving dari E8 ke E6
