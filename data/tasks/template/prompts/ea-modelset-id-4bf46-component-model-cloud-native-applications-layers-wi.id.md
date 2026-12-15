Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 29 elemen dan 29 hubungan.
Judul: Component Model: Cloud Native Applications Layers with Mobile, Workflow, Rules

Elemen:
E1. Container "Traditional Web Application"
E2. Container "CaaS Application"
E3. ApplicationComponent "Presentation" (di dalam E1)
E4. ApplicationComponent "Presentation Web Application"
E5. ApplicationComponent "Presentation Mobile Application" (di dalam E2)
E6. ApplicationComponent "3rd Party Application" (di dalam E2)
E7. ApplicationComponent "Process Managers" (di dalam E1)
E8. Label "Web, Mobile and 3rd Party uses similar connectivity." (di dalam E2)
E9. ApplicationComponent "Asynchronous Business Logic" (di dalam E2)
E10. ApplicationComponent "Application Services" (di dalam E2)
E11. ApplicationComponent "Application Services" (di dalam E1)
E12. ApplicationComponent "Queue Manager"
E13. ApplicationComponent "Big Data Processing" (di dalam E2)
E14. ApplicationComponent "Persistence Schema" (di dalam E2)
E15. ApplicationComponent "Application Integration Manager" (di dalam E2)
E16. ApplicationComponent "Session Manager" (di dalam E2)
E17. ApplicationComponent "Caching Manager" (di dalam E2)
E18. ApplicationComponent "Technical Managers" (di dalam E1)
E19. ApplicationComponent "Business Rules Engine" (di dalam E2)
E20. ApplicationComponent "Workflow" (di dalam E2)
E21. TechnologyFunction "Middleware" (di dalam E1)
E22. TechnologyFunction "Queue Manager"
E23. TechnologyFunction "NoSQL DB" (di dalam E2)
E24. TechnologyFunction "SQL DB" (di dalam E2)
E25. TechnologyFunction "Application Server" (di dalam E2)
E26. TechnologyFunction "Data Grid" (di dalam E2)
E27. TechnologyFunction "Business Rules Engine" (di dalam E2)
E28. TechnologyFunction "Integration Bus" (di dalam E2)
E29. TechnologyFunction "Business Process Manager" (di dalam E2)

Hubungan:
R1. Serving dari E18 ke E11
R2. Serving dari E21 ke E18
R3. Serving dari E11 ke E7
R4. Serving dari E7 ke E3
R5. Line dari E5 ke E8
R6. Line dari E6 ke E8
R7. Serving dari E20 ke E4
R8. Serving dari E28 ke E15
R9. Serving dari E23 ke E14
R10. Serving dari E29 ke E20
R11. Serving dari E27 ke E19
R12. Serving dari E14 ke E9
R13. Serving dari E14 ke E10
R14. Serving dari E16 ke E4
R15. Serving dari E19 ke E4
R16. Serving dari E15 ke E10
R17. Serving dari E15 ke E4
R18. Serving dari E26 ke E17
R19. Serving dari E25 ke E16
R20. Serving dari E17 ke E4
R21. Serving dari E24 ke E14
R22. Serving dari E13 ke E9
R23. Serving dari E13 ke E10
R24. Serving dari E10 ke E4
R25. Serving dari E9 ke E10
R26. Serving dari E9 ke E4
R27. Line dari E4 ke E8
R28. Serving dari E12 ke E9
R29. Serving dari E22 ke E12
