Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 24 hubungan.
Judul: Usage

Elemen:
E1. BusinessActor "Worker"
E2. BusinessProcess "Perform Corporative Analysis"
E3. BusinessRole "General Analyst"
E4. BusinessRole "Manager"
E5. BusinessRole "Architect"
E6. BusinessProcess "Export Corporative Model" (di dalam E2)
E7. BusinessProcess "Get Updated Version of the Enterprise Model" (di dalam E2)
E8. BusinessProcess "Provide Updated Data" (di dalam E2)
E9. ApplicationService "Open Exchange File Format Import"
E10. ApplicationService "Open Exchange File Format Export"
E11. ApplicationService "File Versioning"
E12. ApplicationInterface "SaaS Tool Portal"
E13. ApplicationService "Corporative Information Analysis"
E14. ApplicationComponent "SaaS Tool"
E15. ApplicationComponent "Archi"
E16. ApplicationComponent "Git Client"
E17. Artifact "Corporative Model (GRAFICO)"
E18. Node "SaaS Tool Infrastructure"
E19. Node "Client Environment"

Hubungan:
R1. Realization dari E14 ke E13
R2. Realization dari E14 ke E9
R3. Composition dari E14 ke E12
R4. Realization dari E18 ke E14
R5. Realization dari E16 ke E11
R6. Serving dari E17 ke E15
R7. Serving dari E17 ke E16
R8. Realization dari E15 ke E10
R9. Assignment dari E1 ke E5
R10. Assignment dari E1 ke E4
R11. Assignment dari E1 ke E3
R12. Assignment dari E5 ke E2
R13. Serving dari E10 ke E6
R14. Serving dari E11 ke E7
R15. Triggering dari E7 ke E6
R16. Triggering dari E6 ke E8
R17. Serving dari E9 ke E8
R18. Serving dari E12 ke E4
R19. Serving dari E12 ke E5
R20. Serving dari E12 ke E3
R21. Assignment dari E12 ke E13
R22. Assignment dari E19 ke E17
R23. Realization dari E19 ke E16
R24. Realization dari E19 ke E15
