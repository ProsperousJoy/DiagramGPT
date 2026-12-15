Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 35 elements and 18 relationships.
Title: API viewpoint

Elements:
E1. Artifact "Data Space"
E2. CommunicationNetwork "Internet"
E3. ApplicationComponent "Authentication Middleware"
E4. ApplicationInterface "API"
E5. ApplicationFunction "Authentication" (inside E3)
E6. ApplicationComponent "Autoscaling Group" (inside E4)
E7. ApplicationService "Authentication Service" (inside E5)
E8. ApplicationEvent "Client request for service"
E9. ApplicationComponent "Application Instance" (inside E6)
E10. Artifact "SQL Data Space" (inside E1)
E11. TechnologyService "Read-Replica" (inside E1)
E12. ApplicationComponent "API Layer 1" (inside E9)
E13. ApplicationComponent "Application Component 1" (inside E9)
E14. TechnologyService "Data Access Service"
E15. ApplicationService "Endpoint #1" (inside E12)
E16. ApplicationService "Application Service #1" (inside E12)
E17. ApplicationComponent "App Component #1" (inside E13)
E18. ApplicationFunction "Input Validation" (inside E3)
E19. ApplicationComponent "HTTP(S) Load Balancer"
E20. AndJunction "Junction (copy)" (inside E13)
E21. ApplicationService "Request Validation Service" (inside E35)
E22. AndJunction "Junction (copy)" (inside E12)
E23. AndJunction "Junction (copy)" (inside E13)
E24. AndJunction "Junction (copy)" (inside E12)
E25. AndJunction "Junction (copy)" (inside E13)
E26. AndJunction "Junction (copy)" (inside E12)
E27. ApplicationService "Endpoint #N" (inside E12)
E28. ApplicationService "Application Service #N" (inside E12)
E29. ApplicationComponent "App Component #N" (inside E13)
E30. Artifact "NoSQL Data Space" (inside E1)
E31. ApplicationEvent "API Response"
E32. Representation "Representation" (inside E31)
E33. Artifact "Virtual Data Space" (inside E1)
E34. DataObject "Data" (inside E32)
E35. ApplicationFunction "Output Validation" (inside E31)

Relationships:
R1. Flow from E2 to E8
R2. Triggering from E8 to E7
R3. Serving from E7 to E21
R4. Triggering from E21 to E19
R5. Triggering from E19 to E15
R6. Triggering from E19 to E27
R7. Serving from E15 to E16
R8. Flow from E15 to E31
R9. Serving from E27 to E28
R10. Flow from E27 to E31
R11. Triggering from E28 to E29
R12. Triggering from E16 to E17
R13. Triggering from E17 to E14
R14. Triggering from E29 to E14
R15. Triggering from E31 to E2
R16. Access with accessType=Write from E21 to E32
R17. Access with accessType=Write from E14 to E1
R18. Association from E10 to E11
