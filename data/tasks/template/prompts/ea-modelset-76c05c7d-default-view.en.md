Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 32 elements and 19 relationships.
Title: Default View

Elements:
E1. Container "Bussnies layer"
E2. BusinessRole "Monitoring user" (inside E1)
E3. BusinessActor "User" (inside E1)
E4. BusinessRole "Observer" (inside E1)
E5. BusinessEvent "Work on pc" (inside E1)
E6. BusinessProcess "Create Activity" (inside E1)
E7. BusinessProcess "View historical data" (inside E1)
E8. BusinessActor "User" (inside E1)
E9. BusinessProcess "Create Event" (inside E1)
E10. BusinessProcess "User view" (inside E1)
E11. Container "Application layer"
E12. ApplicationComponent "Client program" (inside E11)
E13. ApplicationService "WCF service transaction User" (inside E11)
E14. ApplicationComponent "Application server program" (inside E11)
E15. ApplicationFunction "Monitoring user" (inside E12)
E16. ApplicationFunction "Create hosting WCF service" (inside E14)
E17. ApplicationFunction "Create monitoring events" (inside E14)
E18. ApplicationFunction "Send user information" (inside E12)
E19. ApplicationFunction "Save user to DB" (inside E11)
E20. ApplicationFunction "Read and write from Database" (inside E14)
E21. ApplicationFunction "View data" (inside E14)
E22. DataObject "Sqlite Database" (inside E11)
E23. Container "Hardware layer"
E24. Node "Client" (inside E23)
E25. Node "Application server" (inside E23)
E26. CommunicationNetwork "LAN network" (inside E23)
E27. Device "User PC" (inside E24)
E28. SystemSoftware "ClientProgram" (inside E24)
E29. Device "User PC (copy)" (inside E25)
E30. SystemSoftware "Application server program" (inside E25)
E31. Path "Communication Path" (inside E27)
E32. Path "Communication Path (copy)" (inside E29)

Relationships:
R1. Serving from E8 to E2
R2. Triggering from E6 to E12
R3. Serving from E3 to E4
R4. Serving from E4 to E9
R5. Serving from E4 to E7
R6. Triggering from E2 to E5
R7. Flow from E9 to E10
R8. Association from E5 to E6
R9. Triggering from E10 to E14
R10. Triggering from E7 to E14
R11. Association from E24 to E26
R12. Serving from E24 to E12
R13. Association from E25 to E26
R14. Serving from E25 to E14
R15. Realization from E16 to E13
R16. Access with accessType=Write from E20 to E22
R17. Flow from E13 to E19
R18. Serving from E18 to E13
R19. Access with accessType=Write from E19 to E22
