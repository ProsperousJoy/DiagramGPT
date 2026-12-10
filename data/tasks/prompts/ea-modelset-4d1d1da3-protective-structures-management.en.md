Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 49 elements and 39 relationships.
Title: Protective Structures Management

Elements:
E1. Grouping "External Business Service"
E2. BusinessService "Protective Structures Management Service"
E3. BusinessService "Testing Service" (inside E2)
E4. BusinessService "Maintenaince Service" (inside E2)
E5. Grouping "Protective Structures Management Process"
E6. BusinessObject "Analysis Report" (inside E5)
E7. BusinessObject "Test Report" (inside E5)
E8. BusinessObject "Final Report" (inside E5)
E9. BusinessProcess "Protective Structures Management Process"
E10. Product "Infrastructure"
E11. BusinessProcess "Analyze structure" (inside E9)
E12. BusinessProcess "Test structure" (inside E9)
E13. BusinessProcess "Maintenance" (inside E9)
E14. BusinessEvent "Inspection event"
E15. BusinessRole "Affected Population"
E16. BusinessRole "Inspector"
E17. BusinessRole "Technician"
E18. BusinessActor "Population"
E19. BusinessActor "Employee"
E20. BusinessActor "Contractor"
E21. Grouping "Application Layer"
E22. ApplicationService "Structo Service" (inside E21)
E23. ApplicationService "Structure Management Service" (inside E22)
E24. ApplicationService "Reporting Service" (inside E22)
E25. ApplicationComponent "Structo Application"
E26. ApplicationComponent "Structure Management Function" (inside E25)
E27. ApplicationComponent "Reporting Component" (inside E25)
E28. Grouping "Technological Layer"
E29. Grouping "Grouping" (inside E21)
E30. TechnologyService "Structor Data Access Service"
E31. TechnologyInterface "Structor Client Interface"
E32. TechnologyService "Access Structure Data" (inside E30)
E33. TechnologyService "Access Report Data" (inside E30)
E34. Device "Desktop PC" (inside E28)
E35. SystemSoftware "Structo Client Software" (inside E34)
E36. TechnologyInterface "Technology Interface" (inside E28)
E37. Node "Mainframe" (inside E28)
E38. SystemSoftware "Application Server" (inside E37)
E39. SystemSoftware "File Server" (inside E37)
E40. SystemSoftware "DBMS" (inside E37)
E41. Device "Commvault Backup" (inside E28)
E42. CommunicationNetwork "LAN" (inside E28)
E43. Device "Cisco Identity Service Engine" (inside E28)
E44. Node "Cloud" (inside E28)
E45. Node "DBMS VM" (inside E44)
E46. Node "Application Server VM" (inside E44)
E47. Node "Storage" (inside E44)
E48. Node "File Server VM" (inside E44)
E49. Node "DMS VM" (inside E44)

Relationships:
R1. Serving from E36 to E34
R2. Association from E39 to E38
R3. Association from E38 to E40
R4. Composition from E38 to E36
R5. Composition from E34 to E31
R6. Realization from E34 to E30
R7. Association from E46 to E49
R8. Composition from E46 to E36
R9. Association from E41 to E42
R10. Association from E41 to E44
R11. Aggregation from E42 to E44
R12. Association from E43 to E44
R13. Association from E43 to E42
R14. Serving from E22 to E9
R15. Triggering from E14 to E9
R16. Triggering from E9 to E10
R17. Triggering from E11 to E12
R18. Access with accessType=Write from E11 to E6
R19. Realization from E12 to E3
R20. Access with accessType=Write from E12 to E7
R21. Access with accessType=Read from E12 to E6
R22. Realization from E13 to E4
R23. Access with accessType=Read from E13 to E7
R24. Access with accessType=Write from E13 to E8
R25. Triggering from E3 to E4
R26. Triggering from E18 to E15
R27. Serving from E10 to E15
R28. Triggering from E20 to E16
R29. Serving from E20 to E17
R30. Triggering from E19 to E17
R31. Serving from E19 to E16
R32. Serving from E16 to E11
R33. Triggering from E17 to E12
R34. Triggering from E17 to E13
R35. Realization from E26 to E23
R36. Realization from E27 to E24
R37. Serving from E30 to E25
R38. Serving from E31 to E25
R39. Triggering from E31 to E30
