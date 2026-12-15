Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 19 hubungan.
Judul: bi-businter-overview

Elemen:
E1. BusinessRole "Data Consumer"
E2. BusinessFunction "User Management"
E3. BusinessFunction "Evidence Retrieval"
E4. BusinessService "Evidence Processing"
E5. BusinessFunction "User Identification" (di dalam E2)
E6. BusinessFunction "Evidence Provider Discovery" (di dalam E3)
E7. BusinessFunction "Evidence Requesting" (di dalam E3)
E8. BusinessInteraction "Evidence Request Exchange"
E9. BusinessInteraction "Identity Exchange"
E10. BusinessInteraction "Competent Authority Information Exchange"
E11. BusinessInteraction "Evidence Exchange"
E12. BusinessFunction "Evidence Provisioning"
E13. BusinessService "User Authentication Service"
E14. BusinessService "Competent Authority Lookup Service"
E15. BusinessService "Evidence Request Processing"
E16. BusinessFunction "Evidence Transmission" (di dalam E12)
E17. BusinessRole "Identity Provider"
E18. BusinessRole "Evidence Service Broker"
E19. BusinessRole "Data Provider"
E20. BusinessFunction "Service Offering Publication"
E21. BusinessInteraction "Service Offering Exchange"
E22. BusinessService "Offering Management Service"

Hubungan:
R1. Composition dari E16 ke E11
R2. Assignment dari E17 ke E13
R3. Assignment dari E1 ke E2
R4. Assignment dari E1 ke E3
R5. Assignment dari E1 ke E4
R6. Assignment dari E19 ke E12
R7. Assignment dari E19 ke E20
R8. Assignment dari E19 ke E15
R9. Assignment dari E18 ke E14
R10. Assignment dari E18 ke E22
R11. Composition dari E20 ke E21
R12. Composition dari E6 ke E10
R13. Composition dari E7 ke E8
R14. Composition dari E5 ke E9
R15. Serving dari E13 ke E9
R16. Serving dari E14 ke E10
R17. Serving dari E22 ke E21
R18. Serving dari E15 ke E8
R19. Serving dari E4 ke E11
