Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 86 elemen dan 93 hubungan.
Judul: Master: Architecture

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
E43. DataObject "Aggregate Data"
E44. Node "Application Server: Documentation"
E45. Node "Application Server: Metadata"
E46. Node "Application Server: CRUD"
E47. Node "Mongo Database"
E48. Node "Relational Database"
E49. Node "Messaging Broker"
E50. Node "Enterprise Service Bus"
E51. Artifact "Swagger WAR" (di dalam E44)
E52. Artifact "Metadata Application EAR" (di dalam E45)
E53. Artifact "lightblue-metadata.json" (di dalam E45)
E54. Artifact "CRUD Service EAR" (di dalam E46)
E55. Artifact "lightblue-crud.json" (di dalam E46)
E56. Artifact "Metadata Collection" (di dalam E47)
E57. Artifact "Entity Collection" (di dalam E47)
E58. Artifact "Entity Schema" (di dalam E48)
E59. Artifact "Entity JMS Queue" (di dalam E49)
E60. Artifact "Publish Queue" (di dalam E49)
E61. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (di dalam E50)
E62. Device "swagger" (di dalam E44)
E63. Device "metadata" (di dalam E45)
E64. Artifact "Metadata Service EAR" (di dalam E45)
E65. Device "data" (di dalam E46)
E66. Artifact "CRUD Application EAR" (di dalam E46)
E67. Device "mongo" (di dalam E47)
E68. Device "rdbms" (di dalam E48)
E69. Device "broker" (di dalam E49)
E70. SystemSoftware "JBoss EAP"
E71. Artifact "JDBC DataSource"
E72. Artifact "lightblue-datastore.json"
E73. SystemSoftware "Mongo Database"
E74. TechnologyInterface "ANSI SQL 92"
E75. SystemSoftware "RDBMS"
E76. SystemSoftware "JBoss A-MQ"
E77. TechnologyInterface "JMS"
E78. TechnologyService "J2EE Container"
E79. TechnologyService "NoSQL Database"
E80. TechnologyService "RDBMS"
E81. SystemSoftware "Postgres DB"
E82. SystemSoftware "Apache Karaf"
E83. TechnologyService "Messaging Service"
E84. SystemSoftware "MySQL DB"
E85. SystemSoftware "Oracle DB"
E86. TechnologyService "OSGI Container"

Hubungan:
R1. Aggregation dari E26 ke E13
R2. Composition dari E26 ke E11
R3. Realization dari E26 ke E31
R4. Aggregation dari E26 ke E9
R5. Assignment dari E4 ke E31
R6. Serving dari E4 ke E27
R7. Access dengan accessType=Read dari E31 ke E39
R8. Access dengan accessType=Read dari E31 ke E40
R9. Assignment dari E3 ke E30
R10. Serving dari E3 ke E24
R11. Access dengan accessType=Read dari E30 ke E39
R12. Access dengan accessType=Read dari E30 ke E38
R13. Aggregation dari E25 ke E14
R14. Realization dari E25 ke E30
R15. Aggregation dari E25 ke E13
R16. Realization dari E24 ke E29
R17. Access dengan accessType=Read dari E23 ke E12
R18. Realization dari E23 ke E28
R19. Access dengan accessType=ReadWrite dari E21 ke E36
R20. Serving dari E16 ke E21
R21. Serving dari E15 ke E16
R22. Serving dari E15 ke E21
R23. Specialization dari E20 ke E15
R24. Access dengan accessType=ReadWrite dari E20 ke E35
R25. Specialization dari E19 ke E15
R26. Access dengan accessType=ReadWrite dari E19 ke E34
R27. Assignment dari E2 ke E29
R28. Assignment dari E1 ke E28
R29. Access dengan accessType=ReadWrite dari E9 ke E33
R30. Specialization dari E9 ke E25
R31. Access dengan accessType=Write dari E8 ke E12 "creates"
R32. Specialization dari E8 ke E13
R33. Assignment dari E70 ke E71
R34. Realization dari E70 ke E78
R35. Assignment dari E46 ke E72
R36. Aggregation dari E46 ke E70
R37. Realization dari E54 ke E31
R38. Assignment dari E65 ke E55
R39. Assignment dari E65 ke E54
R40. Assignment dari E65 ke E66
R41. Realization dari E55 ke E40
R42. Realization dari E66 ke E32
R43. Aggregation dari E45 ke E70
R44. Assignment dari E45 ke E72
R45. Realization dari E52 ke E29
R46. Realization dari E64 ke E30
R47. Assignment dari E63 ke E53
R48. Assignment dari E63 ke E64
R49. Assignment dari E63 ke E52
R50. Realization dari E53 ke E38
R51. Aggregation dari E44 ke E70
R52. Realization dari E51 ke E28
R53. Assignment dari E62 ke E51
R54. Assignment dari E77 ke E83
R55. Serving dari E77 ke E21
R56. Serving dari E77 ke E22
R57. Serving dari E77 ke E50
R58. Composition dari E82 ke E76
R59. Realization dari E82 ke E86
R60. Realization dari E76 ke E83
R61. Aggregation dari E49 ke E76
R62. Realization dari E59 ke E36
R63. Assignment dari E69 ke E60
R64. Assignment dari E69 ke E59
R65. Realization dari E60 ke E37
R66. Specialization dari E85 ke E75
R67. Aggregation dari E48 ke E75
R68. Assignment dari E68 ke E58
R69. Realization dari E58 ke E35
R70. Realization dari E73 ke E79
R71. Aggregation dari E47 ke E73
R72. Realization dari E56 ke E33
R73. Realization dari E57 ke E34
R74. Assignment dari E67 ke E57
R75. Assignment dari E67 ke E56
R76. Association dari E18 ke E13
R77. Association dari E42 ke E21
R78. Association dari E41 ke E20
R79. Realization dari E75 ke E80
R80. Specialization dari E84 ke E75
R81. Association dari E7 ke E16
R82. Realization dari E72 ke E39
R83. Realization dari E71 ke E39
R84. Specialization dari E81 ke E75
R85. Serving dari E74 ke E20
R86. Assignment dari E74 ke E80
R87. Serving dari E17 ke E26
R88. Access dengan accessType=Write dari E22 ke E37
R89. Specialization dari E22 ke E17
R90. Specialization dari E10 ke E17
R91. Access dengan accessType=Read dari E50 ke E60
R92. Realization dari E27 ke E32
R93. Assignment dari E5 ke E32
