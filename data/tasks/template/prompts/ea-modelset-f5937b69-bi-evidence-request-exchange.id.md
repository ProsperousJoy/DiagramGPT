Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 5 hubungan.
Judul: bi-evidence-request-exchange

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessObject "Evidence Request"
E3. BusinessRole "Data Provider"
E4. BusinessFunction "Evidence Retrieval" (di dalam E1)
E5. BusinessFunction "Evidence Provisioning" (di dalam E3)
E6. BusinessFunction "Evidence Requesting" (di dalam E4)
E7. BusinessInteraction "Evidence Request Exchange"
E8. BusinessService "Evidence Request Processing"

Hubungan:
R1. Access dengan accessType=ReadWrite dari E7 ke E2
R2. Composition dari E6 ke E7
R3. Assignment dari E3 ke E8
R4. Realization dari E5 ke E8
R5. Serving dari E8 ke E7
