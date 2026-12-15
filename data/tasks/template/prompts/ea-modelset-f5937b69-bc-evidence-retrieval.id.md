Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 8 elemen dan 8 hubungan.
Judul: bc-evidence-retrieval

Elemen:
E1. BusinessFunction "Evidence Retrieval"
E2. BusinessFunction "Evidence Provider Discovery" (di dalam E1)
E3. BusinessFunction "Evidence Requesting" (di dalam E1)
E4. BusinessObject "Evidence Type"
E5. BusinessObject "CA Information"
E6. BusinessObject "Evidence Request"
E7. BusinessInteraction "Competent Authority Information Exchange"
E8. BusinessInteraction "Evidence Request Exchange"

Hubungan:
R1. Access dengan accessType=Read dari E3 ke E5
R2. Composition dari E3 ke E8
R3. Access dengan accessType=Write dari E3 ke E6
R4. Access dengan accessType=Read dari E2 ke E4
R5. Access dengan accessType=Write dari E2 ke E5
R6. Composition dari E2 ke E7
R7. Access dengan accessType=ReadWrite dari E8 ke E6
R8. Access dengan accessType=ReadWrite dari E7 ke E5
