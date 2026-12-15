Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 8 hubungan.
Judul: isa-broker-overview

Elemen:
E1. BusinessRole "Evidence Service Broker"
E2. BusinessFunction "Competent Authority Lookup"
E3. BusinessFunction "Service Offering Management"
E4. ApplicationComponent "PePPOL Directory"
E5. ApplicationComponent "eDelivery"
E6. ApplicationFunction "Participant Lookup" (di dalam E4)
E7. ApplicationFunction "Participant Directory Management" (di dalam E4)
E8. ApplicationFunction "Capability Management" (di dalam E5)
E9. ApplicationComponent "Participant Directory" (di dalam E4)
E10. ApplicationComponent "SMP" (di dalam E5)

Hubungan:
R1. Assignment dari E1 ke E2
R2. Assignment dari E1 ke E3
R3. Realization dari E6 ke E2
R4. Assignment dari E9 ke E6
R5. Assignment dari E9 ke E7
R6. Realization dari E7 ke E3
R7. Assignment dari E10 ke E8
R8. Realization dari E8 ke E3
