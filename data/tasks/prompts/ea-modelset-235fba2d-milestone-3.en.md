Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 66 elements and 69 relationships.
Title: Milestone 3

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
E20. ApplicationComponent "Publish Hook"
E21. ApplicationComponent "Swagger"
E22. ApplicationComponent "Metadata Application"
E23. ApplicationComponent "Abstract Metadata"
E24. ApplicationComponent "Mediator"
E25. ApplicationComponent "Data Application"
E26. ApplicationService "Swagger Service"
E27. ApplicationService "Metadata Application"
E28. ApplicationService "Metadata REST Resource"
E29. ApplicationService "Data REST Resource"
E30. ApplicationService "Data Application"
E31. DataObject "Metadata"
E32. DataObject "Entity Data"
E33. DataObject "Published Message"
E34. DataObject "Metadata Configuration"
E35. DataObject "Datastore Configuration"
E36. DataObject "CRUD Configuration"
E37. Node "Application Server: Documentation"
E38. Node "Application Server: Metadata"
E39. Node "Application Server: CRUD"
E40. Node "Mongo Database"
E41. Node "Messaging Broker"
E42. Node "Enterprise Service Bus"
E43. Artifact "Swagger WAR" (inside E37)
E44. Artifact "Metadata Application EAR" (inside E38)
E45. Artifact "lightblue-metadata.json" (inside E38)
E46. Artifact "CRUD Service EAR" (inside E39)
E47. Artifact "lightblue-crud.json" (inside E39)
E48. Artifact "Metadata Collection" (inside E40)
E49. Artifact "Entity Collection" (inside E40)
E50. Artifact "Publish Queue" (inside E41)
E51. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (inside E42)
E52. Device "swagger" (inside E37)
E53. Device "metadata" (inside E38)
E54. Artifact "Metadata Service EAR" (inside E38)
E55. Device "data" (inside E39)
E56. Artifact "CRUD Application EAR" (inside E39)
E57. Device "mongo" (inside E40)
E58. Device "broker" (inside E41)
E59. SystemSoftware "JBoss EAP"
E60. Artifact "lightblue-datastore.json"
E61. SystemSoftware "Mongo Database"
E62. SystemSoftware "JBoss A-MQ"
E63. TechnologyInterface "JMS"
E64. TechnologyService "J2EE Container"
E65. TechnologyService "NoSQL Database"
E66. TechnologyService "Messaging Service"

Relationships:
R1. Composition from E24 to E11
R2. Realization from E24 to E29
R3. Aggregation from E24 to E13
R4. Aggregation from E24 to E9
R5. Assignment from E4 to E29
R6. Access with accessType=Read from E29 to E35
R7. Access with accessType=Read from E29 to E36
R8. Assignment from E3 to E28
R9. Serving from E3 to E22
R10. Access with accessType=Read from E28 to E34
R11. Access with accessType=Read from E28 to E35
R12. Aggregation from E23 to E13
R13. Realization from E23 to E28
R14. Aggregation from E23 to E14
R15. Realization from E22 to E27
R16. Access with accessType=Read from E21 to E12
R17. Realization from E21 to E26
R18. Serving from E15 to E16
R19. Access with accessType=ReadWrite from E19 to E32
R20. Specialization from E19 to E15
R21. Assignment from E2 to E27
R22. Assignment from E1 to E26
R23. Access with accessType=ReadWrite from E9 to E31
R24. Specialization from E9 to E23
R25. Access with accessType=Write from E8 to E12 "creates"
R26. Specialization from E8 to E13
R27. Realization from E59 to E64
R28. Aggregation from E39 to E59
R29. Assignment from E39 to E60
R30. Realization from E46 to E29
R31. Assignment from E55 to E47
R32. Assignment from E55 to E56
R33. Assignment from E55 to E46
R34. Realization from E47 to E36
R35. Realization from E56 to E30
R36. Aggregation from E38 to E59
R37. Assignment from E38 to E60
R38. Realization from E44 to E27
R39. Realization from E54 to E28
R40. Assignment from E53 to E44
R41. Assignment from E53 to E45
R42. Assignment from E53 to E54
R43. Realization from E45 to E34
R44. Aggregation from E37 to E59
R45. Realization from E43 to E26
R46. Assignment from E52 to E43
R47. Serving from E63 to E20
R48. Serving from E63 to E42
R49. Assignment from E63 to E66
R50. Realization from E62 to E66
R51. Aggregation from E41 to E62
R52. Assignment from E58 to E50
R53. Realization from E50 to E33
R54. Realization from E61 to E65
R55. Aggregation from E40 to E61
R56. Realization from E48 to E31
R57. Realization from E49 to E32
R58. Assignment from E57 to E49
R59. Assignment from E57 to E48
R60. Association from E18 to E13
R61. Association from E7 to E16
R62. Realization from E60 to E35
R63. Serving from E17 to E24
R64. Access with accessType=Write from E20 to E33
R65. Specialization from E20 to E17
R66. Specialization from E10 to E17
R67. Access with accessType=Read from E42 to E50
R68. Realization from E25 to E30
R69. Assignment from E5 to E30
