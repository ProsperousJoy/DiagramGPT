Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 19 hubungan.
Judul: Maintenance Activity Diagram

Elemen:
E1. Artifact "Maintenance Strategy & Planning Documentation"
E2. Artifact "Downtime Reports"
E3. Artifact "Preventive Maintenance Reports"
E4. Artifact "Regulator Requirements"
E5. Artifact "Product Testing Schedule & Report"
E6. BusinessProcess "Maintenance Process"
E7. BusinessProcess "Maintenance Planning" (di dalam E6)
E8. BusinessProcess "Gather Data and Calculate Downtime" (di dalam E6)
E9. BusinessProcess "Preventive Maintenance" (di dalam E6)
E10. BusinessProcess "Compulsory Maintenance" (di dalam E6)
E11. BusinessProcess "Operational Maintenance" (di dalam E6)
E12. BusinessProcess "Product Testing" (di dalam E6)
E13. Artifact "Logistics Requirements"
E14. Artifact "Preventive Maintenance Schedule"
E15. Artifact "Parts Procurement Lists"
E16. Artifact "Monthly Product Assurance Report"
E17. Artifact "Documentation"
E18. Artifact "Compulsory Maintenance Schedules"
E19. Artifact "Operational Maintenance Reports"

Hubungan:
R1. Triggering dari E7 ke E8
R2. Access dengan accessType=Read dari E7 ke E1
R3. Access dengan accessType=Write dari E7 ke E13
R4. Triggering dari E8 ke E9
R5. Access dengan accessType=Read dari E8 ke E2
R6. Access dengan accessType=Write dari E8 ke E14
R7. Triggering dari E9 ke E10
R8. Access dengan accessType=Read dari E9 ke E3
R9. Access dengan accessType=Write dari E9 ke E15
R10. Access dengan accessType=Write dari E9 ke E18
R11. Triggering dari E10 ke E11
R12. Access dengan accessType=Read dari E10 ke E15
R13. Access dengan accessType=Write dari E10 ke E19
R14. Triggering dari E11 ke E12
R15. Access dengan accessType=Read dari E11 ke E4
R16. Access dengan accessType=Write dari E11 ke E16
R17. Access dengan accessType=Read dari E11 ke E16
R18. Access dengan accessType=Read dari E12 ke E5
R19. Access dengan accessType=Write dari E12 ke E17
