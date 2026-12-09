Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 17 elemen dan 15 hubungan.
Judul: Data Provision - Functional View

Elemen:
E1. BusinessProcess "Find and Retrieve Requested Evidence" (di dalam E16)
E2. BusinessProcess "Provide Evidence to DC" (di dalam E16)
E3. BusinessInteraction "Provide Data to DC"
E4. BusinessInteraction "Consent Data Provision to DC" (di dalam E3)
E5. BusinessProcess "Gather Data" (di dalam E3)
E6. BusinessProcess "Deliver Data to DC" (di dalam E3)
E7. BusinessProcess "Authorize DC to Access Data" (di dalam E3)
E8. BusinessFunction "Provisioning Authorization Management"
E9. BusinessFunction "Data Protection"
E10. BusinessFunction "Evidence Management"
E11. BusinessFunction "Cross-Border Evidence Provision"
E12. BusinessFunction "Evidence Extraction" (di dalam E10)
E13. BusinessFunction "Evidence Transmission" (di dalam E11)
E14. BusinessFunction "Cross-Border Evidence Exchange"
E15. BusinessRole "Data Subject"
E16. BusinessRole "Data Provider"
E17. BusinessActor "MS-B Administration"

Hubungan:
R1. Flow dari E7 ke E4
R2. Flow dari E4 ke E5
R3. Flow dari E5 ke E6
R4. Serving dari E9 ke E4
R5. Assignment dari E16 ke E11
R6. Assignment dari E16 ke E8
R7. Assignment dari E16 ke E10
R8. Assignment dari E15 ke E9
R9. Serving dari E8 ke E7
R10. Serving dari E8 ke E4
R11. Serving dari E11 ke E6
R12. Serving dari E12 ke E5
R13. Serving dari E14 ke E6
R14. Assignment dari E17 ke E16
R15. Flow dari E1 ke E2
