Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 32 elemen dan 19 hubungan.
Judul: Default View

Elemen:
E1. Container "Bussnies layer"
E2. BusinessRole "Monitoring user" (di dalam E1)
E3. BusinessActor "User" (di dalam E1)
E4. BusinessRole "Observer" (di dalam E1)
E5. BusinessEvent "Work on pc" (di dalam E1)
E6. BusinessProcess "Create Activity" (di dalam E1)
E7. BusinessProcess "View historical data" (di dalam E1)
E8. BusinessActor "User" (di dalam E1)
E9. BusinessProcess "Create Event" (di dalam E1)
E10. BusinessProcess "User view" (di dalam E1)
E11. Container "Application layer"
E12. ApplicationComponent "Client program" (di dalam E11)
E13. ApplicationService "WCF service transaction User" (di dalam E11)
E14. ApplicationComponent "Application server program" (di dalam E11)
E15. ApplicationFunction "Monitoring user" (di dalam E12)
E16. ApplicationFunction "Create hosting WCF service" (di dalam E14)
E17. ApplicationFunction "Create monitoring events" (di dalam E14)
E18. ApplicationFunction "Send user information" (di dalam E12)
E19. ApplicationFunction "Save user to DB" (di dalam E11)
E20. ApplicationFunction "Read and write from Database" (di dalam E14)
E21. ApplicationFunction "View data" (di dalam E14)
E22. DataObject "Sqlite Database" (di dalam E11)
E23. Container "Hardware layer"
E24. Node "Client" (di dalam E23)
E25. Node "Application server" (di dalam E23)
E26. CommunicationNetwork "LAN network" (di dalam E23)
E27. Device "User PC" (di dalam E24)
E28. SystemSoftware "ClientProgram" (di dalam E24)
E29. Device "User PC (copy)" (di dalam E25)
E30. SystemSoftware "Application server program" (di dalam E25)
E31. Path "Communication Path" (di dalam E27)
E32. Path "Communication Path (copy)" (di dalam E29)

Hubungan:
R1. Serving dari E8 ke E2
R2. Triggering dari E6 ke E12
R3. Serving dari E3 ke E4
R4. Serving dari E4 ke E9
R5. Serving dari E4 ke E7
R6. Triggering dari E2 ke E5
R7. Flow dari E9 ke E10
R8. Association dari E5 ke E6
R9. Triggering dari E10 ke E14
R10. Triggering dari E7 ke E14
R11. Association dari E24 ke E26
R12. Serving dari E24 ke E12
R13. Association dari E25 ke E26
R14. Serving dari E25 ke E14
R15. Realization dari E16 ke E13
R16. Access dengan accessType=Write dari E20 ke E22
R17. Flow dari E13 ke E19
R18. Serving dari E18 ke E13
R19. Access dengan accessType=Write dari E19 ke E22
