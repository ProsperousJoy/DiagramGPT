Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 11 hubungan.
Judul: isa-participant-exchange

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Evidence Service Broker"
E3. BusinessFunction "Evidence Retrieval"
E4. BusinessInteraction "Competent Authority Information Exchange"
E5. BusinessFunction "Evidence Provider Discovery" (di dalam E3)
E6. BusinessService "Competent Authority Lookup Service"
E7. ApplicationComponent "TOOP Connector"
E8. ApplicationComponent "PePPOL Directory"
E9. ApplicationFunction "Data Provider Discovery" (di dalam E7)
E10. ApplicationFunction "Participant Lookup" (di dalam E8)
E11. ApplicationService "Data Provider Lookup Service"
E12. ApplicationComponent "Participant Directory" (di dalam E8)
E13. ApplicationInterface "Data Provider Lookup Interface"

Hubungan:
R1. Assignment dari E12 ke E10
R2. Composition dari E12 ke E13
R3. Realization dari E10 ke E11
R4. Assignment dari E1 ke E3
R5. Assignment dari E2 ke E6
R6. Serving dari E9 ke E5
R7. Composition dari E5 ke E4
R8. Serving dari E6 ke E4
R9. Serving dari E11 ke E9
R10. Realization dari E11 ke E6
R11. Assignment dari E13 ke E11
