Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 29 hubungan.
Judul: Microservice Infraestrutura Depedency

Elemen:
E1. Node "Frontend Node"
E2. Node "Auth Node"
E3. Node "Analysis Node"
E4. Node "Library Node"
E5. Node "Account Node"
E6. Node "Model Node"
E7. Node "Settings Node"
E8. Node "Organization Node"
E9. Node "Load Node"
E10. Node "Database Node"
E11. Node "Queue Manager Node"
E12. SystemSoftware "Neo4j Server" (di dalam E10)
E13. SystemSoftware "MongoDB Server" (di dalam E10)
E14. Node "SaaS Tool Storage"
E15. Artifact "analysisdb (Documento/Graph)" (di dalam E14)
E16. Artifact "librarydb (Document)" (di dalam E14)
E17. Artifact "modeldb (Document)" (di dalam E14)
E18. Artifact "accountdb (Document)" (di dalam E14)
E19. Artifact "settingsdb (Document)" (di dalam E14)
E20. Artifact "organizationdb (Document)" (di dalam E14)
E21. Artifact "authdb (Document)" (di dalam E14)

Hubungan:
R1. Serving dari E14 ke E2
R2. Serving dari E15 ke E12
R3. Serving dari E16 ke E13
R4. Serving dari E17 ke E13
R5. Serving dari E18 ke E13
R6. Serving dari E19 ke E13
R7. Serving dari E20 ke E13
R8. Serving dari E21 ke E13
R9. Serving dari E3 ke E1
R10. Serving dari E3 ke E9
R11. Serving dari E4 ke E1
R12. Serving dari E4 ke E9
R13. Serving dari E6 ke E1
R14. Serving dari E6 ke E9
R15. Serving dari E5 ke E1
R16. Serving dari E5 ke E9
R17. Serving dari E10 ke E6
R18. Serving dari E10 ke E5
R19. Serving dari E10 ke E4
R20. Serving dari E10 ke E3
R21. Serving dari E10 ke E7
R22. Serving dari E10 ke E8
R23. Serving dari E11 ke E9
R24. Serving dari E9 ke E1
R25. Serving dari E2 ke E1
R26. Serving dari E7 ke E9
R27. Serving dari E7 ke E1
R28. Serving dari E8 ke E9
R29. Serving dari E8 ke E1
