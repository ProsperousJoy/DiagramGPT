Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 80 elements and 87 relationships.
Title: Milestone 5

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
E43. Node "Application Server: Documentation"
E44. Node "Application Server: Metadata"
E45. Node "Application Server: CRUD"
E46. Node "Mongo Database"
E47. Node "Relational Database"
E48. Node "Messaging Broker"
E49. Node "Enterprise Service Bus"
E50. Artifact "Swagger WAR" (inside E43)
E51. Artifact "Metadata Application EAR" (inside E44)
E52. Artifact "lightblue-metadata.json" (inside E44)
E53. Artifact "CRUD Service EAR" (inside E45)
E54. Artifact "lightblue-crud.json" (inside E45)
E55. Artifact "Metadata Collection" (inside E46)
E56. Artifact "Entity Collection" (inside E46)
E57. Artifact "Entity Schema" (inside E47)
E58. Artifact "Entity JMS Queue" (inside E48)
E59. Artifact "Publish Queue" (inside E48)
E60. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (inside E49)
E61. Device "swagger" (inside E43)
E62. Device "metadata" (inside E44)
E63. Artifact "Metadata Service EAR" (inside E44)
E64. Device "data" (inside E45)
E65. Artifact "CRUD Application EAR" (inside E45)
E66. Device "mongo" (inside E46)
E67. Device "rdbms" (inside E47)
E68. Device "broker" (inside E48)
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

Relationships:
R1. Composition from E26 to E11
R2. Realization from E26 to E31
R3. Aggregation from E26 to E13
R4. Aggregation from E26 to E9
R5. Assignment from E4 to E31
R6. Access with accessType=Read from E31 to E39
R7. Access with accessType=Read from E31 to E40
R8. Assignment from E3 to E30
R9. Serving from E3 to E24
R10. Access with accessType=Read from E30 to E38
R11. Access with accessType=Read from E30 to E39
R12. Aggregation from E25 to E14
R13. Realization from E25 to E30
R14. Aggregation from E25 to E13
R15. Realization from E24 to E29
R16. Access with accessType=Read from E23 to E12
R17. Realization from E23 to E28
R18. Access with accessType=ReadWrite from E21 to E36
R19. Serving from E16 to E21
R20. Serving from E15 to E16
R21. Serving from E15 to E21
R22. Access with accessType=ReadWrite from E20 to E35
R23. Specialization from E20 to E15
R24. Specialization from E19 to E15
R25. Access with accessType=ReadWrite from E19 to E34
R26. Assignment from E2 to E29
R27. Assignment from E1 to E28
R28. Access with accessType=ReadWrite from E9 to E33
R29. Specialization from E9 to E25
R30. Specialization from E8 to E13
R31. Access with accessType=Write from E8 to E12 "creates"
R32. Assignment from E69 to E70
R33. Realization from E69 to E77
R34. Aggregation from E45 to E69
R35. Assignment from E45 to E71
R36. Realization from E53 to E31
R37. Assignment from E64 to E53
R38. Assignment from E64 to E54
R39. Assignment from E64 to E65
R40. Realization from E54 to E40
R41. Realization from E65 to E32
R42. Assignment from E44 to E71
R43. Aggregation from E44 to E69
R44. Realization from E51 to E29
R45. Realization from E63 to E30
R46. Assignment from E62 to E63
R47. Assignment from E62 to E52
R48. Assignment from E62 to E51
R49. Realization from E52 to E38
R50. Aggregation from E43 to E69
R51. Realization from E50 to E28
R52. Assignment from E61 to E50
R53. Assignment from E76 to E80
R54. Serving from E76 to E21
R55. Serving from E76 to E22
R56. Serving from E76 to E49
R57. Realization from E75 to E80
R58. Aggregation from E48 to E75
R59. Realization from E58 to E36
R60. Assignment from E68 to E58
R61. Assignment from E68 to E59
R62. Realization from E59 to E37
R63. Aggregation from E47 to E74
R64. Assignment from E67 to E57
R65. Realization from E57 to E35
R66. Realization from E72 to E78
R67. Aggregation from E46 to E72
R68. Realization from E55 to E33
R69. Realization from E56 to E34
R70. Assignment from E66 to E55
R71. Assignment from E66 to E56
R72. Association from E18 to E13
R73. Association from E42 to E21
R74. Association from E41 to E20
R75. Realization from E74 to E79
R76. Association from E7 to E16
R77. Realization from E71 to E39
R78. Realization from E70 to E39
R79. Serving from E73 to E20
R80. Assignment from E73 to E79
R81. Serving from E17 to E26
R82. Specialization from E22 to E17
R83. Access with accessType=Write from E22 to E37
R84. Specialization from E10 to E17
R85. Access with accessType=Read from E49 to E59
R86. Realization from E27 to E32
R87. Assignment from E5 to E32
