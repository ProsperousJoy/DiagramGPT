Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 11 elemen dan 8 hubungan.
Judul: dp-broker-mgt-process

Elemen:
E1. BusinessProcess "Manage Evidence Provisioning Service"
E2. BusinessRole "Data Provider"
E3. BusinessActor "Competent Authority"
E4. BusinessProcess "Identify Evidence Provisioning Capability" (di dalam E1)
E5. BusinessProcess "Publish Service Offering" (di dalam E1)
E6. BusinessObject "Service Offering"
E7. BusinessProcess "Manage Competent Authority Service Offering"
E8. BusinessRole "Evidence Service Broker"
E9. BusinessActor "Network Management Agency"
E10. BusinessProcess "Validate Service Offering" (di dalam E7)
E11. BusinessProcess "Update Service Offering" (di dalam E7)

Hubungan:
R1. Flow dari E4 ke E5
R2. Access dengan accessType=Write dari E5 ke E6
R3. Assignment dari E2 ke E1
R4. Assignment dari E8 ke E7
R5. Access dengan accessType=Read dari E7 ke E6
R6. Flow dari E10 ke E11
R7. Assignment dari E3 ke E2
R8. Assignment dari E9 ke E8
