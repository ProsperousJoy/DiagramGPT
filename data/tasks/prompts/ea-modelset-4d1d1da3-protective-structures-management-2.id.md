Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 41 elemen dan 35 hubungan.
Judul: Protective Structures Management

Elemen:
E1. Grouping "External Business Service"
E2. BusinessService "Protective Structures Management Service"
E3. BusinessService "Testing Service" (di dalam E2)
E4. BusinessService "Maintenaince Service" (di dalam E2)
E5. Grouping "Protective Structures Management Process"
E6. BusinessObject "Analysis Report" (di dalam E5)
E7. BusinessObject "Test Report" (di dalam E5)
E8. BusinessObject "Final Report" (di dalam E5)
E9. BusinessProcess "Protective Structures Management Process"
E10. Product "Infrastructure" (di dalam E5)
E11. BusinessProcess "Analyze structure" (di dalam E9)
E12. BusinessProcess "Test structure" (di dalam E9)
E13. BusinessProcess "Maintenance" (di dalam E9)
E14. BusinessEvent "Inspection event"
E15. OrJunction "lkklklkkl" (di dalam E9)
E16. BusinessRole "Affected Population"
E17. BusinessRole "Inspector"
E18. BusinessRole "Technician"
E19. BusinessActor "Population"
E20. BusinessActor "Employee"
E21. BusinessActor "Contractor"
E22. Grouping "Application Layer"
E23. ApplicationService "Structo Service" (di dalam E22)
E24. ApplicationService "Structure Management Service" (di dalam E23)
E25. ApplicationService "Reporting Service" (di dalam E23)
E26. ApplicationComponent "Structo Application"
E27. ApplicationComponent "Structure Management Function" (di dalam E26)
E28. ApplicationComponent "Reporting Component" (di dalam E26)
E29. Grouping "Technological Layer"
E30. Grouping "Grouping" (di dalam E22)
E31. TechnologyService "Structor Data Access Service"
E32. TechnologyInterface "Structor Client Interface"
E33. TechnologyService "Access Report Data" (di dalam E31)
E34. TechnologyService "Access Structure Data" (di dalam E31)
E35. Device "Desktop PC"
E36. SystemSoftware "Structo Client Software" (di dalam E35)
E37. TechnologyInterface "Technology Interface" (di dalam E29)
E38. Node "Mainframe" (di dalam E29)
E39. SystemSoftware "Application Server" (di dalam E38)
E40. SystemSoftware "File Server" (di dalam E38)
E41. SystemSoftware "DBMS" (di dalam E38)

Hubungan:
R1. Serving dari E37 ke E35
R2. Association dari E40 ke E39
R3. Association dari E39 ke E41
R4. Composition dari E39 ke E37
R5. Serving dari E23 ke E9
R6. Serving dari E10 ke E16
R7. Triggering dari E14 ke E9
R8. Triggering dari E9 ke E10
R9. Triggering dari E11 ke E12
R10. Access dengan accessType=Write dari E11 ke E6
R11. Realization dari E12 ke E3
R12. Access dengan accessType=Read dari E12 ke E6
R13. Access dengan accessType=Write dari E12 ke E7
R14. Triggering dari E12 ke E15
R15. Realization dari E13 ke E4
R16. Access dengan accessType=Read dari E13 ke E7
R17. Access dengan accessType=Write dari E13 ke E8
R18. Triggering dari E15 ke E13
R19. Triggering dari E15 ke E10
R20. Triggering dari E3 ke E4
R21. Triggering dari E19 ke E16
R22. Serving dari E21 ke E18
R23. Triggering dari E21 ke E17
R24. Serving dari E20 ke E17
R25. Triggering dari E20 ke E18
R26. Serving dari E17 ke E11
R27. Triggering dari E18 ke E12
R28. Triggering dari E18 ke E13
R29. Realization dari E27 ke E24
R30. Realization dari E28 ke E25
R31. Composition dari E35 ke E32
R32. Realization dari E35 ke E31
R33. Serving dari E31 ke E26
R34. Serving dari E32 ke E26
R35. Triggering dari E32 ke E31
