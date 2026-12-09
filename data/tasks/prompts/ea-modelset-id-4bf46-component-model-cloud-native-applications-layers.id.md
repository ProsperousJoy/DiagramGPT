Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 20 hubungan.
Judul: Component Model: Cloud Native Applications Layers

Elemen:
E1. Container "Traditional Web Application"
E2. Container "CaaS Application"
E3. ApplicationComponent "Presentation" (di dalam E1)
E4. ApplicationComponent "Presentation Web Application"
E5. ApplicationComponent "Process Managers" (di dalam E1)
E6. ApplicationComponent "Asynchronous Business Logic"
E7. ApplicationComponent "Application Services"
E8. ApplicationComponent "Application Services" (di dalam E1)
E9. ApplicationComponent "Queue Manager"
E10. ApplicationComponent "Persistence Schema"
E11. ApplicationComponent "Application Integration Manager"
E12. ApplicationComponent "Session Manager"
E13. ApplicationComponent "Caching Manager"
E14. ApplicationComponent "Technical Managers" (di dalam E1)
E15. TechnologyFunction "Integration Bus" (di dalam E2)
E16. TechnologyFunction "Middleware" (di dalam E1)
E17. TechnologyFunction "Queue Manager"
E18. TechnologyFunction "NoSQL DB"
E19. TechnologyFunction "SQL DB"
E20. TechnologyFunction "Application Server"
E21. TechnologyFunction "Data Grid"

Hubungan:
R1. Serving dari E14 ke E8
R2. Serving dari E16 ke E14
R3. Serving dari E8 ke E5
R4. Serving dari E5 ke E3
R5. Serving dari E15 ke E11
R6. Serving dari E6 ke E7
R7. Serving dari E6 ke E4
R8. Serving dari E7 ke E4
R9. Serving dari E9 ke E6
R10. Serving dari E10 ke E6
R11. Serving dari E10 ke E7
R12. Serving dari E11 ke E7
R13. Serving dari E11 ke E4
R14. Serving dari E12 ke E4
R15. Serving dari E13 ke E4
R16. Serving dari E17 ke E9
R17. Serving dari E18 ke E10
R18. Serving dari E19 ke E10
R19. Serving dari E20 ke E12
R20. Serving dari E21 ke E13
