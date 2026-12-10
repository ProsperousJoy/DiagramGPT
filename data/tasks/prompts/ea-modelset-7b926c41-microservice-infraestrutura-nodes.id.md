Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 39 elemen dan 19 hubungan.
Judul: Microservice Infraestrutura Nodes

Elemen:
E1. ApplicationComponent "Frontend"
E2. ApplicationComponent "Model Service"
E3. ApplicationComponent "Account Service"
E4. ApplicationComponent "Analysis Service"
E5. ApplicationComponent "Library Service"
E6. ApplicationCollaboration "Load System"
E7. ApplicationComponent "Settings Service"
E8. ApplicationComponent "Organization Service"
E9. ApplicationComponent "Auth Service"
E10. Node "SaaS Tool Infrastructure"
E11. Artifact "SaaS Tool Build (html + css)" (di dalam E10)
E12. Artifact "auth-service.js"
E13. Node "Frontend Node" (di dalam E10)
E14. Node "Model Node" (di dalam E10)
E15. Node "Account Node" (di dalam E10)
E16. Node "Analysis Node" (di dalam E10)
E17. Node "Library Node" (di dalam E10)
E18. Node "Load Node" (di dalam E10)
E19. Node "Settings Node" (di dalam E10)
E20. Node "Organization Node" (di dalam E10)
E21. Node "Database Node" (di dalam E10)
E22. Node "Queue Manager Node" (di dalam E10)
E23. Node "Auth Node"
E24. SystemSoftware "Neo4j Server" (di dalam E21)
E25. SystemSoftware "Redis" (di dalam E23)
E26. Artifact "kafka log" (di dalam E22)
E27. SystemSoftware "Nginx" (di dalam E13)
E28. SystemSoftware "NodeJS" (di dalam E20)
E29. SystemSoftware "MongoDB Server" (di dalam E21)
E30. SystemSoftware "Kafka Server" (di dalam E22)
E31. SystemSoftware "Ubuntu 12.x" (di dalam E23)
E32. Node "SaaS Tool Storage"
E33. Artifact "modeldb (Document)" (di dalam E32)
E34. Artifact "accountdb (Document)" (di dalam E32)
E35. Artifact "analysisdb (Documento/Graph)" (di dalam E32)
E36. Artifact "librarydb (Document)" (di dalam E32)
E37. Artifact "settingsdb (Document)" (di dalam E32)
E38. Artifact "organizationdb (Document)" (di dalam E32)
E39. Artifact "authdb (Document)" (di dalam E32)

Hubungan:
R1. Assignment dari E13 ke E11
R2. Realization dari E16 ke E4
R3. Realization dari E14 ke E2
R4. Realization dari E17 ke E5
R5. Realization dari E15 ke E3
R6. Realization dari E11 ke E1
R7. Realization dari E18 ke E6
R8. Realization dari E19 ke E7
R9. Association dari E19 ke E37
R10. Realization dari E20 ke E8
R11. Association dari E20 ke E38
R12. Association dari E35 ke E16
R13. Association dari E36 ke E17
R14. Association dari E33 ke E14
R15. Association dari E34 ke E15
R16. Association dari E39 ke E23
R17. Assignment dari E23 ke E12
R18. Serving dari E23 ke E10
R19. Realization dari E12 ke E9
