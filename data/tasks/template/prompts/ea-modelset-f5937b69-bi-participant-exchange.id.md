Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 6 hubungan.
Judul: bi-participant-exchange

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessObject "CA Info Request"
E3. BusinessRole "Evidence Service Broker"
E4. BusinessFunction "Evidence Retrieval" (di dalam E1)
E5. BusinessInteraction "Competent Authority Information Exchange"
E6. BusinessFunction "Evidence Provider Discovery" (di dalam E4)
E7. BusinessFunction "Competent Authority Lookup" (di dalam E3)
E8. BusinessObject "CA Information"
E9. BusinessService "Competent Authority Lookup Service"

Hubungan:
R1. Composition dari E6 ke E5
R2. Assignment dari E3 ke E9
R3. Realization dari E7 ke E9
R4. Access dengan accessType=ReadWrite dari E5 ke E8
R5. Access dengan accessType=ReadWrite dari E5 ke E2
R6. Serving dari E9 ke E5
