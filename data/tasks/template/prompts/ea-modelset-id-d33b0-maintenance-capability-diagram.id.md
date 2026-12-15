Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 9 elemen dan 13 hubungan.
Judul: Maintenance Capability Diagram

Elemen:
E1. Capability "Maintenance"
E2. Capability "Maintenance & Testing"
E3. BusinessProcess "Maintenance Process"
E4. BusinessProcess "Maintenance Planning" (di dalam E3)
E5. BusinessProcess "Gather Data and Calculate Downtime" (di dalam E3)
E6. BusinessProcess "Preventive Maintenance" (di dalam E3)
E7. BusinessProcess "Compulsory Maintenance" (di dalam E3)
E8. BusinessProcess "Operational Maintenance" (di dalam E3)
E9. BusinessProcess "Product Testing" (di dalam E3)

Hubungan:
R1. Realization dari E3 ke E1
R2. Triggering dari E4 ke E5
R3. Realization dari E4 ke E2
R4. Triggering dari E5 ke E6
R5. Realization dari E5 ke E2
R6. Triggering dari E6 ke E7
R7. Realization dari E6 ke E2
R8. Triggering dari E7 ke E8
R9. Realization dari E7 ke E2
R10. Triggering dari E8 ke E9
R11. Realization dari E8 ke E2
R12. Realization dari E9 ke E2
R13. Composition dari E1 ke E2
