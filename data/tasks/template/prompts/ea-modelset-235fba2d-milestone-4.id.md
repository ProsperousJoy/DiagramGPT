Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 70 elemen dan 76 hubungan.
Judul: Milestone 4

Elemen:
E1. ApplicationInterface "Swagger UI"
E2. ApplicationInterface "Metadata Management Application"
E3. ApplicationInterface "Metadata REST API"
E4. ApplicationInterface "Data REST API"
E5. ApplicationInterface "Data Management Application"
E6. Label "Name: lightblue Architecture File: lightblue.archimate Author: Naveen Malik IRC: nmalik Email: nmalik@redhat.com"
E7. Gap "MS3: Aggregator"
E8. ApplicationComponent "Swagger Documentation Plugin"
E9. ApplicationComponent "Mongo Metadata"
E10. ApplicationComponent "Audit Hook"
E11. ApplicationComponent "Controller"
E12. DataObject "Swagger Resource"
E13. ApplicationComponent "Documentation Plugin"
E14. ApplicationComponent "Metadata Controller"
E15. ApplicationComponent "CRUD Controller" (di dalam E11)
E16. ApplicationComponent "Aggregator Controller" (di dalam E11)
E17. ApplicationComponent "Hook"
E18. Gap "MS2: Docs"
E19. ApplicationComponent "Mongo CRUD Controller" (di dalam E11)
E20. ApplicationComponent "Async Controller" (di dalam E11)
E21. ApplicationComponent "Publish Hook"
E22. ApplicationComponent "Swagger"
E23. ApplicationComponent "Metadata Application"
E24. ApplicationComponent "Abstract Metadata"
E25. ApplicationComponent "Mediator"
E26. ApplicationComponent "Data Application"
E27. ApplicationService "Swagger Service"
E28. ApplicationService "Metadata Application"
E29. ApplicationService "Metadata REST Resource"
E30. ApplicationService "Data REST Resource"
E31. ApplicationService "Data Application"
E32. DataObject "Metadata"
E33. DataObject "Entity Data"
E34. DataObject "Entity Message"
E35. DataObject "Published Message"
E36. DataObject "Metadata Configuration"
E37. DataObject "Datastore Configuration"
E38. DataObject "CRUD Configuration"
E39. Gap "MS4: Async"
E40. Node "Application Server: Documentation"
E41. Node "Application Server: Metadata"
E42. Node "Application Server: CRUD"
E43. Node "Mongo Database"
E44. Node "Messaging Broker"
E45. Node "Enterprise Service Bus"
E46. Artifact "Swagger WAR" (di dalam E40)
E47. Artifact "Metadata Application EAR" (di dalam E41)
E48. Artifact "lightblue-metadata.json" (di dalam E41)
E49. Artifact "CRUD Service EAR" (di dalam E42)
E50. Artifact "lightblue-crud.json" (di dalam E42)
E51. Artifact "Metadata Collection" (di dalam E43)
E52. Artifact "Entity Collection" (di dalam E43)
E53. Artifact "Entity JMS Queue" (di dalam E44)
E54. Artifact "Publish Queue" (di dalam E44)
E55. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (di dalam E45)
E56. Device "swagger" (di dalam E40)
E57. Device "metadata" (di dalam E41)
E58. Artifact "Metadata Service EAR" (di dalam E41)
E59. Device "data" (di dalam E42)
E60. Artifact "CRUD Application EAR" (di dalam E42)
E61. Device "mongo" (di dalam E43)
E62. Device "broker" (di dalam E44)
E63. SystemSoftware "JBoss EAP"
E64. Artifact "lightblue-datastore.json"
E65. SystemSoftware "Mongo Database"
E66. SystemSoftware "JBoss A-MQ"
E67. TechnologyInterface "JMS"
E68. TechnologyService "J2EE Container"
E69. TechnologyService "NoSQL Database"
E70. TechnologyService "Messaging Service"

Hubungan:
R1. Aggregation dari E25 ke E13
R2. Realization dari E25 ke E30
R3. Composition dari E25 ke E11
R4. Aggregation dari E25 ke E9
R5. Assignment dari E4 ke E30
R6. Access dengan accessType=Read dari E30 ke E38
R7. Access dengan accessType=Read dari E30 ke E37
R8. Assignment dari E3 ke E29
R9. Serving dari E3 ke E23
R10. Access dengan accessType=Read dari E29 ke E36
R11. Access dengan accessType=Read dari E29 ke E37
R12. Aggregation dari E24 ke E14
R13. Aggregation dari E24 ke E13
R14. Realization dari E24 ke E29
R15. Realization dari E23 ke E28
R16. Access dengan accessType=Read dari E22 ke E12
R17. Realization dari E22 ke E27
R18. Access dengan accessType=ReadWrite dari E20 ke E34
R19. Serving dari E16 ke E20
R20. Serving dari E15 ke E20
R21. Serving dari E15 ke E16
R22. Specialization dari E19 ke E15
R23. Access dengan accessType=ReadWrite dari E19 ke E33
R24. Assignment dari E2 ke E28
R25. Assignment dari E1 ke E27
R26. Access dengan accessType=ReadWrite dari E9 ke E32
R27. Specialization dari E9 ke E24
R28. Access dengan accessType=Write dari E8 ke E12 "creates"
R29. Specialization dari E8 ke E13
R30. Realization dari E63 ke E68
R31. Assignment dari E42 ke E64
R32. Aggregation dari E42 ke E63
R33. Realization dari E49 ke E30
R34. Assignment dari E59 ke E49
R35. Assignment dari E59 ke E60
R36. Assignment dari E59 ke E50
R37. Realization dari E50 ke E38
R38. Realization dari E60 ke E31
R39. Assignment dari E41 ke E64
R40. Aggregation dari E41 ke E63
R41. Realization dari E47 ke E28
R42. Realization dari E58 ke E29
R43. Assignment dari E57 ke E58
R44. Assignment dari E57 ke E47
R45. Assignment dari E57 ke E48
R46. Realization dari E48 ke E36
R47. Aggregation dari E40 ke E63
R48. Realization dari E46 ke E27
R49. Assignment dari E56 ke E46
R50. Assignment dari E67 ke E70
R51. Serving dari E67 ke E45
R52. Serving dari E67 ke E20
R53. Serving dari E67 ke E21
R54. Realization dari E66 ke E70
R55. Aggregation dari E44 ke E66
R56. Realization dari E53 ke E34
R57. Assignment dari E62 ke E53
R58. Assignment dari E62 ke E54
R59. Realization dari E54 ke E35
R60. Realization dari E65 ke E69
R61. Aggregation dari E43 ke E65
R62. Realization dari E51 ke E32
R63. Realization dari E52 ke E33
R64. Assignment dari E61 ke E52
R65. Assignment dari E61 ke E51
R66. Association dari E18 ke E13
R67. Association dari E39 ke E20
R68. Association dari E7 ke E16
R69. Realization dari E64 ke E37
R70. Serving dari E17 ke E25
R71. Access dengan accessType=Write dari E21 ke E35
R72. Specialization dari E21 ke E17
R73. Specialization dari E10 ke E17
R74. Access dengan accessType=Read dari E45 ke E54
R75. Realization dari E26 ke E31
R76. Assignment dari E5 ke E31
