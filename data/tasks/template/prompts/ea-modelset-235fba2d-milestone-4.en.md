Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 70 elements and 76 relationships.
Title: Milestone 4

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
E20. ApplicationComponent "Async Controller" (inside E11)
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
E46. Artifact "Swagger WAR" (inside E40)
E47. Artifact "Metadata Application EAR" (inside E41)
E48. Artifact "lightblue-metadata.json" (inside E41)
E49. Artifact "CRUD Service EAR" (inside E42)
E50. Artifact "lightblue-crud.json" (inside E42)
E51. Artifact "Metadata Collection" (inside E43)
E52. Artifact "Entity Collection" (inside E43)
E53. Artifact "Entity JMS Queue" (inside E44)
E54. Artifact "Publish Queue" (inside E44)
E55. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (inside E45)
E56. Device "swagger" (inside E40)
E57. Device "metadata" (inside E41)
E58. Artifact "Metadata Service EAR" (inside E41)
E59. Device "data" (inside E42)
E60. Artifact "CRUD Application EAR" (inside E42)
E61. Device "mongo" (inside E43)
E62. Device "broker" (inside E44)
E63. SystemSoftware "JBoss EAP"
E64. Artifact "lightblue-datastore.json"
E65. SystemSoftware "Mongo Database"
E66. SystemSoftware "JBoss A-MQ"
E67. TechnologyInterface "JMS"
E68. TechnologyService "J2EE Container"
E69. TechnologyService "NoSQL Database"
E70. TechnologyService "Messaging Service"

Relationships:
R1. Aggregation from E25 to E13
R2. Realization from E25 to E30
R3. Composition from E25 to E11
R4. Aggregation from E25 to E9
R5. Assignment from E4 to E30
R6. Access with accessType=Read from E30 to E38
R7. Access with accessType=Read from E30 to E37
R8. Assignment from E3 to E29
R9. Serving from E3 to E23
R10. Access with accessType=Read from E29 to E36
R11. Access with accessType=Read from E29 to E37
R12. Aggregation from E24 to E14
R13. Aggregation from E24 to E13
R14. Realization from E24 to E29
R15. Realization from E23 to E28
R16. Access with accessType=Read from E22 to E12
R17. Realization from E22 to E27
R18. Access with accessType=ReadWrite from E20 to E34
R19. Serving from E16 to E20
R20. Serving from E15 to E20
R21. Serving from E15 to E16
R22. Specialization from E19 to E15
R23. Access with accessType=ReadWrite from E19 to E33
R24. Assignment from E2 to E28
R25. Assignment from E1 to E27
R26. Access with accessType=ReadWrite from E9 to E32
R27. Specialization from E9 to E24
R28. Access with accessType=Write from E8 to E12 "creates"
R29. Specialization from E8 to E13
R30. Realization from E63 to E68
R31. Assignment from E42 to E64
R32. Aggregation from E42 to E63
R33. Realization from E49 to E30
R34. Assignment from E59 to E49
R35. Assignment from E59 to E60
R36. Assignment from E59 to E50
R37. Realization from E50 to E38
R38. Realization from E60 to E31
R39. Assignment from E41 to E64
R40. Aggregation from E41 to E63
R41. Realization from E47 to E28
R42. Realization from E58 to E29
R43. Assignment from E57 to E58
R44. Assignment from E57 to E47
R45. Assignment from E57 to E48
R46. Realization from E48 to E36
R47. Aggregation from E40 to E63
R48. Realization from E46 to E27
R49. Assignment from E56 to E46
R50. Assignment from E67 to E70
R51. Serving from E67 to E45
R52. Serving from E67 to E20
R53. Serving from E67 to E21
R54. Realization from E66 to E70
R55. Aggregation from E44 to E66
R56. Realization from E53 to E34
R57. Assignment from E62 to E53
R58. Assignment from E62 to E54
R59. Realization from E54 to E35
R60. Realization from E65 to E69
R61. Aggregation from E43 to E65
R62. Realization from E51 to E32
R63. Realization from E52 to E33
R64. Assignment from E61 to E52
R65. Assignment from E61 to E51
R66. Association from E18 to E13
R67. Association from E39 to E20
R68. Association from E7 to E16
R69. Realization from E64 to E37
R70. Serving from E17 to E25
R71. Access with accessType=Write from E21 to E35
R72. Specialization from E21 to E17
R73. Specialization from E10 to E17
R74. Access with accessType=Read from E45 to E54
R75. Realization from E26 to E31
R76. Assignment from E5 to E31
