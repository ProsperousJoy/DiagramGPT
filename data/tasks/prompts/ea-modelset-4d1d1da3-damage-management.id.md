Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 52 elemen dan 57 hubungan.
Judul: Damage Management

Elemen:
E1. Grouping "External Business Service"
E2. BusinessService "Damage Management Service" (di dalam E1)
E3. Grouping "Damage Management Process"
E4. BusinessObject "Analysis Report" (di dalam E3)
E5. BusinessObject "Plan Report" (di dalam E3)
E6. BusinessObject "Recovery Report" (di dalam E3)
E7. BusinessActor "Population" (di dalam E3)
E8. BusinessProcess "Damage Management Process" (di dalam E3)
E9. Product "Damage recovery" (di dalam E3)
E10. BusinessRole "Affected Population" (di dalam E3)
E11. BusinessProcess "Reconstruction" (di dalam E8)
E12. BusinessEvent "Damage caused by geo-hydrological event" (di dalam E3)
E13. BusinessProcess "Analysis" (di dalam E8)
E14. BusinessProcess "Plan" (di dalam E8)
E15. BusinessProcess "Notification" (di dalam E8)
E16. OrJunction "Junction" (di dalam E8)
E17. OrJunction "Junction" (di dalam E8)
E18. BusinessRole "Technician" (di dalam E3)
E19. BusinessProcess "Reconstruction delegation" (di dalam E8)
E20. Grouping "External Application Services"
E21. ApplicationService "Reporting Service" (di dalam E20)
E22. ApplicationService "Calculation Service" (di dalam E20)
E23. ApplicationService "Planning Service" (di dalam E20)
E24. ApplicationService "Sharing Service" (di dalam E20)
E25. ApplicationService "Notification Service" (di dalam E20)
E26. Grouping "Application Components"
E27. ApplicationComponent "Reporting Component" (di dalam E26)
E28. ApplicationComponent "Calculation Component" (di dalam E26)
E29. ApplicationComponent "Planning Component" (di dalam E26)
E30. ApplicationComponent "Sharing Component" (di dalam E26)
E31. ApplicationComponent "EasyDamage Application" (di dalam E26)
E32. DataObject "Damage object" (di dalam E26)
E33. Grouping "Technology Layer"
E34. TechnologyService "Efficient Data Backup" (di dalam E33)
E35. TechnologyService "Data Storing" (di dalam E33)
E36. TechnologyService "Data Processing" (di dalam E33)
E37. TechnologyService "File Sharing" (di dalam E33)
E38. Device "KVM Console" (di dalam E33)
E39. Node "Mainframe" (di dalam E33)
E40. SystemSoftware "Application Server" (di dalam E39)
E41. SystemSoftware "File Server" (di dalam E39)
E42. TechnologyInterface "Technology Interface" (di dalam E33)
E43. SystemSoftware "DBMS" (di dalam E39)
E44. Device "Commvault Backup" (di dalam E33)
E45. CommunicationNetwork "LAN" (di dalam E33)
E46. Device "Cisco Identity Service Engine" (di dalam E33)
E47. Node "Cloud" (di dalam E33)
E48. Node "DBMS VM" (di dalam E47)
E49. Node "Application Server VM" (di dalam E47)
E50. Node "Storage" (di dalam E47)
E51. Node "File Server VM" (di dalam E47)
E52. Node "DMS VM" (di dalam E47)

Hubungan:
R1. Serving dari E9 ke E10
R2. Triggering dari E8 ke E9
R3. Realization dari E8 ke E2
R4. Triggering dari E13 ke E14
R5. Access dengan accessType=Write dari E13 ke E4
R6. Access dengan accessType=Write dari E14 ke E5
R7. Triggering dari E14 ke E16
R8. Triggering dari E16 ke E11
R9. Triggering dari E16 ke E19
R10. Triggering dari E11 ke E17
R11. Triggering dari E19 ke E17
R12. Access dengan accessType=Write dari E15 ke E6
R13. Triggering dari E17 ke E15
R14. Association dari E4 ke E5
R15. Association dari E5 ke E6
R16. Assignment dari E18 ke E8
R17. Assignment dari E7 ke E10
R18. Triggering dari E12 ke E8
R19. Serving dari E21 ke E13
R20. Triggering dari E21 ke E22
R21. Triggering dari E22 ke E23
R22. Serving dari E22 ke E13
R23. Serving dari E23 ke E14
R24. Triggering dari E23 ke E24
R25. Serving dari E25 ke E15
R26. Triggering dari E24 ke E25
R27. Realization dari E27 ke E21
R28. Realization dari E28 ke E22
R29. Realization dari E29 ke E23
R30. Realization dari E30 ke E25
R31. Flow dari E30 ke E31
R32. Realization dari E30 ke E24
R33. Access dengan accessType=Write dari E31 ke E32
R34. Flow dari E31 ke E30
R35. Composition dari E31 ke E28
R36. Composition dari E31 ke E29
R37. Composition dari E31 ke E27
R38. Serving dari E35 ke E31
R39. Serving dari E36 ke E31
R40. Serving dari E37 ke E31
R41. Serving dari E42 ke E38
R42. Composition dari E39 ke E42
R43. Realization dari E40 ke E36
R44. Association dari E40 ke E43
R45. Realization dari E41 ke E37
R46. Association dari E41 ke E40
R47. Realization dari E43 ke E35
R48. Realization dari E47 ke E35
R49. Realization dari E47 ke E36
R50. Realization dari E47 ke E37
R51. Realization dari E47 ke E34
R52. Association dari E44 ke E45
R53. Association dari E44 ke E47
R54. Aggregation dari E45 ke E47
R55. Association dari E46 ke E45
R56. Association dari E46 ke E47
R57. Serving dari E34 ke E31
