Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 41 elements and 35 relationships.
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
E10. Product "Infrastructure" (inside E5)
E11. BusinessProcess "Analyze structure" (inside E9)
E12. BusinessProcess "Test structure" (inside E9)
E13. BusinessProcess "Maintenance" (inside E9)
E14. BusinessEvent "Inspection event"
E15. OrJunction "lkklklkkl" (inside E9)
E16. BusinessRole "Affected Population"
E17. BusinessRole "Inspector"
E18. BusinessRole "Technician"
E19. BusinessActor "Population"
E20. BusinessActor "Employee"
E21. BusinessActor "Contractor"
E22. Grouping "Application Layer"
E23. ApplicationService "Structo Service" (inside E22)
E24. ApplicationService "Structure Management Service" (inside E23)
E25. ApplicationService "Reporting Service" (inside E23)
E26. ApplicationComponent "Structo Application"
E27. ApplicationComponent "Structure Management Function" (inside E26)
E28. ApplicationComponent "Reporting Component" (inside E26)
E29. Grouping "Technological Layer"
E30. Grouping "Grouping" (inside E22)
E31. TechnologyService "Structor Data Access Service"
E32. TechnologyInterface "Structor Client Interface"
E33. TechnologyService "Access Report Data" (inside E31)
E34. TechnologyService "Access Structure Data" (inside E31)
E35. Device "Desktop PC"
E36. SystemSoftware "Structo Client Software" (inside E35)
E37. TechnologyInterface "Technology Interface" (inside E29)
E38. Node "Mainframe" (inside E29)
E39. SystemSoftware "Application Server" (inside E38)
E40. SystemSoftware "File Server" (inside E38)
E41. SystemSoftware "DBMS" (inside E38)

Relationships:
R1. Serving from E37 to E35
R2. Association from E40 to E39
R3. Association from E39 to E41
R4. Composition from E39 to E37
R5. Serving from E23 to E9
R6. Serving from E10 to E16
R7. Triggering from E14 to E9
R8. Triggering from E9 to E10
R9. Triggering from E11 to E12
R10. Access with accessType=Write from E11 to E6
R11. Realization from E12 to E3
R12. Access with accessType=Read from E12 to E6
R13. Access with accessType=Write from E12 to E7
R14. Triggering from E12 to E15
R15. Realization from E13 to E4
R16. Access with accessType=Read from E13 to E7
R17. Access with accessType=Write from E13 to E8
R18. Triggering from E15 to E13
R19. Triggering from E15 to E10
R20. Triggering from E3 to E4
R21. Triggering from E19 to E16
R22. Serving from E21 to E18
R23. Triggering from E21 to E17
R24. Serving from E20 to E17
R25. Triggering from E20 to E18
R26. Serving from E17 to E11
R27. Triggering from E18 to E12
R28. Triggering from E18 to E13
R29. Realization from E27 to E24
R30. Realization from E28 to E25
R31. Composition from E35 to E32
R32. Realization from E35 to E31
R33. Serving from E31 to E26
R34. Serving from E32 to E26
R35. Triggering from E32 to E31
