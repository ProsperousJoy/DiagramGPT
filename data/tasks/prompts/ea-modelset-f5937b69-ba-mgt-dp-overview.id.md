Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 6 elemen dan 4 hubungan.
Judul: ba-mgt-dp-overview

Elemen:
E1. BusinessProcess "Manage Evidence Provisioning Service"
E2. BusinessProcess "Identify Evidence Provisioning Capability" (di dalam E1)
E3. BusinessProcess "Publish Service Offering" (di dalam E1)
E4. BusinessRole "Data Provider"
E5. BusinessFunction "Service Offering Publication" (di dalam E4)
E6. BusinessInteraction "Service Offering Exchange"

Hubungan:
R1. Assignment dari E4 ke E1
R2. Composition dari E5 ke E6
R3. Serving dari E5 ke E3
R4. Flow dari E2 ke E3
