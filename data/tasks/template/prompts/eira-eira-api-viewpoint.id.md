Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 35 elemen dan 18 hubungan.
Judul: API viewpoint

Elemen:
E1. Artifact "Data Space"
E2. CommunicationNetwork "Internet"
E3. ApplicationComponent "Authentication Middleware"
E4. ApplicationInterface "API"
E5. ApplicationFunction "Authentication" (di dalam E3)
E6. ApplicationComponent "Autoscaling Group" (di dalam E4)
E7. ApplicationService "Authentication Service" (di dalam E5)
E8. ApplicationEvent "Client request for service"
E9. ApplicationComponent "Application Instance" (di dalam E6)
E10. Artifact "SQL Data Space" (di dalam E1)
E11. TechnologyService "Read-Replica" (di dalam E1)
E12. ApplicationComponent "API Layer 1" (di dalam E9)
E13. ApplicationComponent "Application Component 1" (di dalam E9)
E14. TechnologyService "Data Access Service"
E15. ApplicationService "Endpoint #1" (di dalam E12)
E16. ApplicationService "Application Service #1" (di dalam E12)
E17. ApplicationComponent "App Component #1" (di dalam E13)
E18. ApplicationFunction "Input Validation" (di dalam E3)
E19. ApplicationComponent "HTTP(S) Load Balancer"
E20. AndJunction "Junction (copy)" (di dalam E13)
E21. ApplicationService "Request Validation Service" (di dalam E35)
E22. AndJunction "Junction (copy)" (di dalam E12)
E23. AndJunction "Junction (copy)" (di dalam E13)
E24. AndJunction "Junction (copy)" (di dalam E12)
E25. AndJunction "Junction (copy)" (di dalam E13)
E26. AndJunction "Junction (copy)" (di dalam E12)
E27. ApplicationService "Endpoint #N" (di dalam E12)
E28. ApplicationService "Application Service #N" (di dalam E12)
E29. ApplicationComponent "App Component #N" (di dalam E13)
E30. Artifact "NoSQL Data Space" (di dalam E1)
E31. ApplicationEvent "API Response"
E32. Representation "Representation" (di dalam E31)
E33. Artifact "Virtual Data Space" (di dalam E1)
E34. DataObject "Data" (di dalam E32)
E35. ApplicationFunction "Output Validation" (di dalam E31)

Hubungan:
R1. Flow dari E2 ke E8
R2. Triggering dari E8 ke E7
R3. Serving dari E7 ke E21
R4. Triggering dari E21 ke E19
R5. Triggering dari E19 ke E15
R6. Triggering dari E19 ke E27
R7. Serving dari E15 ke E16
R8. Flow dari E15 ke E31
R9. Serving dari E27 ke E28
R10. Flow dari E27 ke E31
R11. Triggering dari E28 ke E29
R12. Triggering dari E16 ke E17
R13. Triggering dari E17 ke E14
R14. Triggering dari E29 ke E14
R15. Triggering dari E31 ke E2
R16. Access dengan accessType=Write dari E21 ke E32
R17. Access dengan accessType=Write dari E14 ke E1
R18. Association dari E10 ke E11
