Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 7 elemen dan 5 hubungan.
Judul: bi-svc-offering-exchange

Elemen:
E1. BusinessRole "Data Provider"
E2. BusinessObject "Service Offering"
E3. BusinessRole "Evidence Service Broker"
E4. BusinessFunction "Service Offering Publication" (di dalam E1)
E5. BusinessInteraction "Service Offering Exchange"
E6. BusinessFunction "Service Offering Management" (di dalam E3)
E7. BusinessService "Offering Management Service"

Hubungan:
R1. Access dengan accessType=ReadWrite dari E5 ke E2
R2. Assignment dari E3 ke E7
R3. Realization dari E6 ke E7
R4. Composition dari E4 ke E5
R5. Serving dari E7 ke E5
