Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 37 elements and 28 relationships.
Title: Layered View

Elements:
E1. Container "External Roles and Actors"
E2. BusinessRole "Insurant" (inside E1)
E3. BusinessActor "Client" (inside E1)
E4. Container "External Business Services"
E5. BusinessService "Claim Registration Service" (inside E4)
E6. BusinessService "Customer Information Service" (inside E4)
E7. BusinessService "Claims Payment Service" (inside E4)
E8. Container "Business processes and internal actors / roles"
E9. BusinessProcess "Handle Claim" (inside E8)
E10. BusinessRole "Insurer" (inside E8)
E11. BusinessActor "Archisurance" (inside E8)
E12. BusinessProcess "Register" (inside E9)
E13. BusinessProcess "Accept" (inside E9)
E14. BusinessProcess "Valuate" (inside E9)
E15. BusinessProcess "Pay" (inside E9)
E16. Container "External Application Services"
E17. BusinessService "Insurance Application Service" (inside E16)
E18. BusinessService "Customer data mutation Service" (inside E16)
E19. BusinessService "Premium Payment Service" (inside E16)
E20. Container "Application Components and Services"
E21. ApplicationComponent "CRM System" (inside E20)
E22. ApplicationComponent "Policy Data Management" (inside E20)
E23. ApplicationComponent "Financial Application" (inside E20)
E24. ApplicationService "CIS" (inside E20)
E25. ApplicationService "Claim InfoServ" (inside E20)
E26. Container "External infrastructure services"
E27. TechnologyService "Claim Files Service" (inside E26)
E28. TechnologyService "Customer File Service" (inside E26)
E29. Container "Infrastructure"
E30. Node "Mainframe" (inside E29)
E31. SystemSoftware "CICS" (inside E30)
E32. Node "Unix Server Farm" (inside E29)
E33. Device "NAS File Server" (inside E29)
E34. Device "Unix Server" (inside E32)
E35. Device "Unix Server" (inside E32)
E36. SystemSoftware "DBMS" (inside E30)
E37. SystemSoftware "Message Queing" (inside E30)

Relationships:
R1. Serving from E18 to E12
R2. Serving from E17 to E12
R3. Serving from E19 to E15
R4. Serving from E27 to E21
R5. Serving from E27 to E22
R6. Serving from E28 to E22
R7. Serving from E28 to E23
R8. Serving from E7 to E2
R9. Serving from E5 to E2
R10. Serving from E6 to E2
R11. Realization from E30 to E27
R12. Realization from E33 to E28
R13. Serving from E25 to E23
R14. Realization from E23 to E19
R15. Realization from E21 to E24
R16. Realization from E21 to E17
R17. Realization from E22 to E25
R18. Realization from E22 to E18
R19. Serving from E24 to E22
R20. Assignment from E10 to E9
R21. Triggering from E14 to E15
R22. Realization from E15 to E7
R23. Triggering from E12 to E13
R24. Realization from E12 to E5
R25. Realization from E13 to E6
R26. Triggering from E13 to E14
R27. Assignment from E11 to E10
R28. Assignment from E3 to E2
