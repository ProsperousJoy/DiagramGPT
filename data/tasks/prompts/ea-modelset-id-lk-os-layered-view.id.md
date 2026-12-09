Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 36 elemen dan 28 hubungan.
Judul: Layered View

Elemen:
E1. Container "External Roles and Actors"
E2. BusinessRole "Insurant" (di dalam E1)
E3. BusinessActor "Client" (di dalam E1)
E4. Container "External Business Services"
E5. BusinessService "Claim Registration Service" (di dalam E4)
E6. BusinessService "Customer Information Service" (di dalam E4)
E7. BusinessService "Claims Payment Service" (di dalam E4)
E8. Container "Business processes and internal actors / roles"
E9. BusinessProcess "Handle Claim" (di dalam E8)
E10. BusinessRole "Insurer" (di dalam E8)
E11. BusinessActor "Archisurance" (di dalam E8)
E12. BusinessProcess "Register" (di dalam E9)
E13. BusinessProcess "Accept" (di dalam E9)
E14. BusinessProcess "Valuate" (di dalam E9)
E15. BusinessProcess "Pay" (di dalam E9)
E16. Container "External Application Services"
E17. ApplicationService "Insurance Application Service" (di dalam E16)
E18. ApplicationService "Customer data mutation Service" (di dalam E16)
E19. ApplicationService "Premium Payment Service" (di dalam E16)
E20. Container "Application Components and Services"
E21. ApplicationComponent "CRM System" (di dalam E20)
E22. ApplicationComponent "Policy Data Management" (di dalam E20)
E23. ApplicationComponent "Financial Application" (di dalam E20)
E24. ApplicationService "CIS" (di dalam E20)
E25. ApplicationService "Claim InfoServ" (di dalam E20)
E26. Container "External infrastructure services"
E27. TechnologyService "Claim Files Service" (di dalam E26)
E28. TechnologyService "Customer File Service" (di dalam E26)
E29. Container "Infrastructure"
E30. Node "Mainframe" (di dalam E29)
E31. SystemSoftware "CICS" (di dalam E30)
E32. Node "Unix Server Farm" (di dalam E29)
E33. Device "NAS File Server" (di dalam E29)
E34. Device "Unix Server" (di dalam E32)
E35. SystemSoftware "DBMS" (di dalam E30)
E36. SystemSoftware "Message Queueing" (di dalam E30)

Hubungan:
R1. Realization dari E30 ke E27
R2. Realization dari E33 ke E28
R3. Triggering dari E12 ke E13
R4. Realization dari E12 ke E5
R5. Realization dari E15 ke E7
R6. Triggering dari E13 ke E14
R7. Realization dari E13 ke E6
R8. Triggering dari E14 ke E15
R9. Assignment dari E11 ke E10
R10. Assignment dari E10 ke E9
R11. Realization dari E22 ke E18
R12. Realization dari E22 ke E25
R13. Realization dari E21 ke E17
R14. Realization dari E21 ke E24
R15. Realization dari E23 ke E19
R16. Serving dari E25 ke E23
R17. Serving dari E24 ke E22
R18. Serving dari E6 ke E2
R19. Serving dari E5 ke E2
R20. Serving dari E7 ke E2
R21. Assignment dari E3 ke E2
R22. Serving dari E28 ke E23
R23. Serving dari E28 ke E22
R24. Serving dari E27 ke E22
R25. Serving dari E27 ke E21
R26. Serving dari E18 ke E12
R27. Serving dari E17 ke E12
R28. Serving dari E19 ke E15
