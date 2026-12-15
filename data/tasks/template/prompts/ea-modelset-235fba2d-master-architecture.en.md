Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 86 elements and 93 relationships.
Title: Master: Architecture

Elements:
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
E15. ApplicationComponent "CRUD Controller" (inside E11)
E16. ApplicationComponent "Aggregator Controller" (inside E11)
E17. ApplicationComponent "Hook"
E18. Gap "MS2: Docs"
E19. ApplicationComponent "Mongo CRUD Controller" (inside E11)
E20. ApplicationComponent "RDBMS CRUD Controller" (inside E11)
E21. ApplicationComponent "Async Controller" (inside E11)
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
E51. Artifact "Swagger WAR" (inside E44)
E52. Artifact "Metadata Application EAR" (inside E45)
E53. Artifact "lightblue-metadata.json" (inside E45)
E54. Artifact "CRUD Service EAR" (inside E46)
E55. Artifact "lightblue-crud.json" (inside E46)
E56. Artifact "Metadata Collection" (inside E47)
E57. Artifact "Entity Collection" (inside E47)
E58. Artifact "Entity Schema" (inside E48)
E59. Artifact "Entity JMS Queue" (inside E49)
E60. Artifact "Publish Queue" (inside E49)
E61. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (inside E50)
E62. Device "swagger" (inside E44)
E63. Device "metadata" (inside E45)
E64. Artifact "Metadata Service EAR" (inside E45)
E65. Device "data" (inside E46)
E66. Artifact "CRUD Application EAR" (inside E46)
E67. Device "mongo" (inside E47)
E68. Device "rdbms" (inside E48)
E69. Device "broker" (inside E49)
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

Relationships:
R1. Aggregation from E26 to E13
R2. Composition from E26 to E11
R3. Realization from E26 to E31
R4. Aggregation from E26 to E9
R5. Assignment from E4 to E31
R6. Serving from E4 to E27
R7. Access with accessType=Read from E31 to E39
R8. Access with accessType=Read from E31 to E40
R9. Assignment from E3 to E30
R10. Serving from E3 to E24
R11. Access with accessType=Read from E30 to E39
R12. Access with accessType=Read from E30 to E38
R13. Aggregation from E25 to E14
R14. Realization from E25 to E30
R15. Aggregation from E25 to E13
R16. Realization from E24 to E29
R17. Access with accessType=Read from E23 to E12
R18. Realization from E23 to E28
R19. Access with accessType=ReadWrite from E21 to E36
R20. Serving from E16 to E21
R21. Serving from E15 to E16
R22. Serving from E15 to E21
R23. Specialization from E20 to E15
R24. Access with accessType=ReadWrite from E20 to E35
R25. Specialization from E19 to E15
R26. Access with accessType=ReadWrite from E19 to E34
R27. Assignment from E2 to E29
R28. Assignment from E1 to E28
R29. Access with accessType=ReadWrite from E9 to E33
R30. Specialization from E9 to E25
R31. Access with accessType=Write from E8 to E12 "creates"
R32. Specialization from E8 to E13
R33. Assignment from E70 to E71
R34. Realization from E70 to E78
R35. Assignment from E46 to E72
R36. Aggregation from E46 to E70
R37. Realization from E54 to E31
R38. Assignment from E65 to E55
R39. Assignment from E65 to E54
R40. Assignment from E65 to E66
R41. Realization from E55 to E40
R42. Realization from E66 to E32
R43. Aggregation from E45 to E70
R44. Assignment from E45 to E72
R45. Realization from E52 to E29
R46. Realization from E64 to E30
R47. Assignment from E63 to E53
R48. Assignment from E63 to E64
R49. Assignment from E63 to E52
R50. Realization from E53 to E38
R51. Aggregation from E44 to E70
R52. Realization from E51 to E28
R53. Assignment from E62 to E51
R54. Assignment from E77 to E83
R55. Serving from E77 to E21
R56. Serving from E77 to E22
R57. Serving from E77 to E50
R58. Composition from E82 to E76
R59. Realization from E82 to E86
R60. Realization from E76 to E83
R61. Aggregation from E49 to E76
R62. Realization from E59 to E36
R63. Assignment from E69 to E60
R64. Assignment from E69 to E59
R65. Realization from E60 to E37
R66. Specialization from E85 to E75
R67. Aggregation from E48 to E75
R68. Assignment from E68 to E58
R69. Realization from E58 to E35
R70. Realization from E73 to E79
R71. Aggregation from E47 to E73
R72. Realization from E56 to E33
R73. Realization from E57 to E34
R74. Assignment from E67 to E57
R75. Assignment from E67 to E56
R76. Association from E18 to E13
R77. Association from E42 to E21
R78. Association from E41 to E20
R79. Realization from E75 to E80
R80. Specialization from E84 to E75
R81. Association from E7 to E16
R82. Realization from E72 to E39
R83. Realization from E71 to E39
R84. Specialization from E81 to E75
R85. Serving from E74 to E20
R86. Assignment from E74 to E80
R87. Serving from E17 to E26
R88. Access with accessType=Write from E22 to E37
R89. Specialization from E22 to E17
R90. Specialization from E10 to E17
R91. Access with accessType=Read from E50 to E60
R92. Realization from E27 to E32
R93. Assignment from E5 to E32
