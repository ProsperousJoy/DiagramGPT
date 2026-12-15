Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 39 elements and 19 relationships.
Title: Microservice Infraestrutura Nodes

Elements:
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
E11. Artifact "SaaS Tool Build (html + css)" (inside E10)
E12. Artifact "auth-service.js"
E13. Node "Frontend Node" (inside E10)
E14. Node "Model Node" (inside E10)
E15. Node "Account Node" (inside E10)
E16. Node "Analysis Node" (inside E10)
E17. Node "Library Node" (inside E10)
E18. Node "Load Node" (inside E10)
E19. Node "Settings Node" (inside E10)
E20. Node "Organization Node" (inside E10)
E21. Node "Database Node" (inside E10)
E22. Node "Queue Manager Node" (inside E10)
E23. Node "Auth Node"
E24. SystemSoftware "Neo4j Server" (inside E21)
E25. SystemSoftware "Redis" (inside E23)
E26. Artifact "kafka log" (inside E22)
E27. SystemSoftware "Nginx" (inside E13)
E28. SystemSoftware "NodeJS" (inside E20)
E29. SystemSoftware "MongoDB Server" (inside E21)
E30. SystemSoftware "Kafka Server" (inside E22)
E31. SystemSoftware "Ubuntu 12.x" (inside E23)
E32. Node "SaaS Tool Storage"
E33. Artifact "modeldb (Document)" (inside E32)
E34. Artifact "accountdb (Document)" (inside E32)
E35. Artifact "analysisdb (Documento/Graph)" (inside E32)
E36. Artifact "librarydb (Document)" (inside E32)
E37. Artifact "settingsdb (Document)" (inside E32)
E38. Artifact "organizationdb (Document)" (inside E32)
E39. Artifact "authdb (Document)" (inside E32)

Relationships:
R1. Assignment from E13 to E11
R2. Realization from E16 to E4
R3. Realization from E14 to E2
R4. Realization from E17 to E5
R5. Realization from E15 to E3
R6. Realization from E11 to E1
R7. Realization from E18 to E6
R8. Realization from E19 to E7
R9. Association from E19 to E37
R10. Realization from E20 to E8
R11. Association from E20 to E38
R12. Association from E35 to E16
R13. Association from E36 to E17
R14. Association from E33 to E14
R15. Association from E34 to E15
R16. Association from E39 to E23
R17. Assignment from E23 to E12
R18. Serving from E23 to E10
R19. Realization from E12 to E9
