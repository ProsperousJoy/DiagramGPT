Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 80 elemen dan 87 hubungan.
Judul: Milestone 5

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
E20. ApplicationComponent "RDBMS CRUD Controller" (di dalam E11)
E21. ApplicationComponent "Async Controller" (di dalam E11)
E22. ApplicationComponent "Publish Hook"
E23. ApplicationComponent "Swagger"
E24. ApplicationComponent "Metadata Application"
E25. ApplicationComponent "Abstract Metadata"
E26. ApplicationComponent "Mediator"
E27. ApplicationComponent "Data Application"
E28. ApplicationService "Swagger Service"
E29. ApplicationService "Metadata Application"
E30. ApplicationService "Metadata REST Resource"
E31. ApplicationService "Data REST Resource"
E32. ApplicationService "Data Application"
E33. DataObject "Metadata"
E34. DataObject "Entity Data"
E35. DataObject "Entity Data"
E36. DataObject "Entity Message"
E37. DataObject "Published Message"
E38. DataObject "Metadata Configuration"
E39. DataObject "Datastore Configuration"
E40. DataObject "CRUD Configuration"
E41. Gap "MS5: RDBMS"
E42. Gap "MS4: Async"
E43. Node "Application Server: Documentation"
E44. Node "Application Server: Metadata"
E45. Node "Application Server: CRUD"
E46. Node "Mongo Database"
E47. Node "Relational Database"
E48. Node "Messaging Broker"
E49. Node "Enterprise Service Bus"
E50. Artifact "Swagger WAR" (di dalam E43)
E51. Artifact "Metadata Application EAR" (di dalam E44)
E52. Artifact "lightblue-metadata.json" (di dalam E44)
E53. Artifact "CRUD Service EAR" (di dalam E45)
E54. Artifact "lightblue-crud.json" (di dalam E45)
E55. Artifact "Metadata Collection" (di dalam E46)
E56. Artifact "Entity Collection" (di dalam E46)
E57. Artifact "Entity Schema" (di dalam E47)
E58. Artifact "Entity JMS Queue" (di dalam E48)
E59. Artifact "Publish Queue" (di dalam E48)
E60. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (di dalam E49)
E61. Device "swagger" (di dalam E43)
E62. Device "metadata" (di dalam E44)
E63. Artifact "Metadata Service EAR" (di dalam E44)
E64. Device "data" (di dalam E45)
E65. Artifact "CRUD Application EAR" (di dalam E45)
E66. Device "mongo" (di dalam E46)
E67. Device "rdbms" (di dalam E47)
E68. Device "broker" (di dalam E48)
E69. SystemSoftware "JBoss EAP"
E70. Artifact "JDBC DataSource"
E71. Artifact "lightblue-datastore.json"
E72. SystemSoftware "Mongo Database"
E73. TechnologyInterface "ANSI SQL 92"
E74. SystemSoftware "RDBMS"
E75. SystemSoftware "JBoss A-MQ"
E76. TechnologyInterface "JMS"
E77. TechnologyService "J2EE Container"
E78. TechnologyService "NoSQL Database"
E79. TechnologyService "RDBMS"
E80. TechnologyService "Messaging Service"

Hubungan:
R1. Composition dari E26 ke E11
R2. Realization dari E26 ke E31
R3. Aggregation dari E26 ke E13
R4. Aggregation dari E26 ke E9
R5. Assignment dari E4 ke E31
R6. Access dengan accessType=Read dari E31 ke E39
R7. Access dengan accessType=Read dari E31 ke E40
R8. Assignment dari E3 ke E30
R9. Serving dari E3 ke E24
R10. Access dengan accessType=Read dari E30 ke E38
R11. Access dengan accessType=Read dari E30 ke E39
R12. Aggregation dari E25 ke E14
R13. Realization dari E25 ke E30
R14. Aggregation dari E25 ke E13
R15. Realization dari E24 ke E29
R16. Access dengan accessType=Read dari E23 ke E12
R17. Realization dari E23 ke E28
R18. Access dengan accessType=ReadWrite dari E21 ke E36
R19. Serving dari E16 ke E21
R20. Serving dari E15 ke E16
R21. Serving dari E15 ke E21
R22. Access dengan accessType=ReadWrite dari E20 ke E35
R23. Specialization dari E20 ke E15
R24. Specialization dari E19 ke E15
R25. Access dengan accessType=ReadWrite dari E19 ke E34
R26. Assignment dari E2 ke E29
R27. Assignment dari E1 ke E28
R28. Access dengan accessType=ReadWrite dari E9 ke E33
R29. Specialization dari E9 ke E25
R30. Specialization dari E8 ke E13
R31. Access dengan accessType=Write dari E8 ke E12 "creates"
R32. Assignment dari E69 ke E70
R33. Realization dari E69 ke E77
R34. Aggregation dari E45 ke E69
R35. Assignment dari E45 ke E71
R36. Realization dari E53 ke E31
R37. Assignment dari E64 ke E53
R38. Assignment dari E64 ke E54
R39. Assignment dari E64 ke E65
R40. Realization dari E54 ke E40
R41. Realization dari E65 ke E32
R42. Assignment dari E44 ke E71
R43. Aggregation dari E44 ke E69
R44. Realization dari E51 ke E29
R45. Realization dari E63 ke E30
R46. Assignment dari E62 ke E63
R47. Assignment dari E62 ke E52
R48. Assignment dari E62 ke E51
R49. Realization dari E52 ke E38
R50. Aggregation dari E43 ke E69
R51. Realization dari E50 ke E28
R52. Assignment dari E61 ke E50
R53. Assignment dari E76 ke E80
R54. Serving dari E76 ke E21
R55. Serving dari E76 ke E22
R56. Serving dari E76 ke E49
R57. Realization dari E75 ke E80
R58. Aggregation dari E48 ke E75
R59. Realization dari E58 ke E36
R60. Assignment dari E68 ke E58
R61. Assignment dari E68 ke E59
R62. Realization dari E59 ke E37
R63. Aggregation dari E47 ke E74
R64. Assignment dari E67 ke E57
R65. Realization dari E57 ke E35
R66. Realization dari E72 ke E78
R67. Aggregation dari E46 ke E72
R68. Realization dari E55 ke E33
R69. Realization dari E56 ke E34
R70. Assignment dari E66 ke E55
R71. Assignment dari E66 ke E56
R72. Association dari E18 ke E13
R73. Association dari E42 ke E21
R74. Association dari E41 ke E20
R75. Realization dari E74 ke E79
R76. Association dari E7 ke E16
R77. Realization dari E71 ke E39
R78. Realization dari E70 ke E39
R79. Serving dari E73 ke E20
R80. Assignment dari E73 ke E79
R81. Serving dari E17 ke E26
R82. Specialization dari E22 ke E17
R83. Access dengan accessType=Write dari E22 ke E37
R84. Specialization dari E10 ke E17
R85. Access dengan accessType=Read dari E49 ke E59
R86. Realization dari E27 ke E32
R87. Assignment dari E5 ke E32
