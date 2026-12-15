Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 49 elemen dan 39 hubungan.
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
E10. Product "Infrastructure"
E11. BusinessProcess "Analyze structure" (di dalam E9)
E12. BusinessProcess "Test structure" (di dalam E9)
E13. BusinessProcess "Maintenance" (di dalam E9)
E14. BusinessEvent "Inspection event"
E15. BusinessRole "Affected Population"
E16. BusinessRole "Inspector"
E17. BusinessRole "Technician"
E18. BusinessActor "Population"
E19. BusinessActor "Employee"
E20. BusinessActor "Contractor"
E21. Grouping "Application Layer"
E22. ApplicationService "Structo Service" (di dalam E21)
E23. ApplicationService "Structure Management Service" (di dalam E22)
E24. ApplicationService "Reporting Service" (di dalam E22)
E25. ApplicationComponent "Structo Application"
E26. ApplicationComponent "Structure Management Function" (di dalam E25)
E27. ApplicationComponent "Reporting Component" (di dalam E25)
E28. Grouping "Technological Layer"
E29. Grouping "Grouping" (di dalam E21)
E30. TechnologyService "Structor Data Access Service"
E31. TechnologyInterface "Structor Client Interface"
E32. TechnologyService "Access Structure Data" (di dalam E30)
E33. TechnologyService "Access Report Data" (di dalam E30)
E34. Device "Desktop PC" (di dalam E28)
E35. SystemSoftware "Structo Client Software" (di dalam E34)
E36. TechnologyInterface "Technology Interface" (di dalam E28)
E37. Node "Mainframe" (di dalam E28)
E38. SystemSoftware "Application Server" (di dalam E37)
E39. SystemSoftware "File Server" (di dalam E37)
E40. SystemSoftware "DBMS" (di dalam E37)
E41. Device "Commvault Backup" (di dalam E28)
E42. CommunicationNetwork "LAN" (di dalam E28)
E43. Device "Cisco Identity Service Engine" (di dalam E28)
E44. Node "Cloud" (di dalam E28)
E45. Node "DBMS VM" (di dalam E44)
E46. Node "Application Server VM" (di dalam E44)
E47. Node "Storage" (di dalam E44)
E48. Node "File Server VM" (di dalam E44)
E49. Node "DMS VM" (di dalam E44)

Hubungan:
R1. Serving dari E36 ke E34
R2. Association dari E39 ke E38
R3. Association dari E38 ke E40
R4. Composition dari E38 ke E36
R5. Composition dari E34 ke E31
R6. Realization dari E34 ke E30
R7. Association dari E46 ke E49
R8. Composition dari E46 ke E36
R9. Association dari E41 ke E42
R10. Association dari E41 ke E44
R11. Aggregation dari E42 ke E44
R12. Association dari E43 ke E44
R13. Association dari E43 ke E42
R14. Serving dari E22 ke E9
R15. Triggering dari E14 ke E9
R16. Triggering dari E9 ke E10
R17. Triggering dari E11 ke E12
R18. Access dengan accessType=Write dari E11 ke E6
R19. Realization dari E12 ke E3
R20. Access dengan accessType=Write dari E12 ke E7
R21. Access dengan accessType=Read dari E12 ke E6
R22. Realization dari E13 ke E4
R23. Access dengan accessType=Read dari E13 ke E7
R24. Access dengan accessType=Write dari E13 ke E8
R25. Triggering dari E3 ke E4
R26. Triggering dari E18 ke E15
R27. Serving dari E10 ke E15
R28. Triggering dari E20 ke E16
R29. Serving dari E20 ke E17
R30. Triggering dari E19 ke E17
R31. Serving dari E19 ke E16
R32. Serving dari E16 ke E11
R33. Triggering dari E17 ke E12
R34. Triggering dari E17 ke E13
R35. Realization dari E26 ke E23
R36. Realization dari E27 ke E24
R37. Serving dari E30 ke E25
R38. Serving dari E31 ke E25
R39. Triggering dari E31 ke E30
