Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 5 elemen dan 4 hubungan.
Judul: ba-mgt-broker-overview

Elemen:
E1. BusinessProcess "Manage Competent Authority Service Offering"
E2. BusinessProcess "Validate Service Offering" (di dalam E1)
E3. BusinessProcess "Update Service Offering" (di dalam E1)
E4. BusinessRole "Evidence Service Broker"
E5. BusinessFunction "Service Offering Management" (di dalam E4)

Hubungan:
R1. Flow dari E2 ke E3
R2. Assignment dari E4 ke E1
R3. Serving dari E5 ke E3
R4. Serving dari E5 ke E2
