Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 64 elements and 67 relationships.
Title: Milestone 2

Elements:
E1. ApplicationInterface "Swagger UI"
E2. ApplicationInterface "Metadata Management Application"
E3. ApplicationInterface "Metadata REST API"
E4. ApplicationInterface "Data REST API"
E5. ApplicationInterface "Data Management Application"
E6. Label "Name: lightblue Architecture File: lightblue.archimate Author: Naveen Malik IRC: nmalik Email: nmalik@redhat.com"
E7. ApplicationComponent "Swagger Documentation Plugin"
E8. ApplicationComponent "Mongo Metadata"
E9. ApplicationComponent "Audit Hook"
E10. ApplicationComponent "Controller"
E11. DataObject "Swagger Resource"
E12. ApplicationComponent "Documentation Plugin"
E13. ApplicationComponent "Metadata Controller"
E14. ApplicationComponent "CRUD Controller" (inside E10)
E15. ApplicationComponent "Hook"
E16. Gap "MS2: Docs"
E17. ApplicationComponent "Mongo CRUD Controller" (inside E10)
E18. ApplicationComponent "Publish Hook"
E19. ApplicationComponent "Swagger"
E20. ApplicationComponent "Metadata Application"
E21. ApplicationComponent "Abstract Metadata"
E22. ApplicationComponent "Mediator"
E23. ApplicationComponent "Data Application"
E24. ApplicationService "Swagger Service"
E25. ApplicationService "Metadata Application"
E26. ApplicationService "Metadata REST Resource"
E27. ApplicationService "Data REST Resource"
E28. ApplicationService "Data Application"
E29. DataObject "Metadata"
E30. DataObject "Entity Data"
E31. DataObject "Published Message"
E32. DataObject "Metadata Configuration"
E33. DataObject "Datastore Configuration"
E34. DataObject "CRUD Configuration"
E35. Node "Application Server: Documentation"
E36. Node "Application Server: Metadata"
E37. Node "Application Server: CRUD"
E38. Node "Mongo Database"
E39. Node "Messaging Broker"
E40. Node "Enterprise Service Bus"
E41. Artifact "Swagger WAR" (inside E35)
E42. Artifact "Metadata Application EAR" (inside E36)
E43. Artifact "lightblue-metadata.json" (inside E36)
E44. Artifact "CRUD Service EAR" (inside E37)
E45. Artifact "lightblue-crud.json" (inside E37)
E46. Artifact "Metadata Collection" (inside E38)
E47. Artifact "Entity Collection" (inside E38)
E48. Artifact "Publish Queue" (inside E39)
E49. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (inside E40)
E50. Device "swagger" (inside E35)
E51. Device "metadata" (inside E36)
E52. Artifact "Metadata Service EAR" (inside E36)
E53. Device "data" (inside E37)
E54. Artifact "CRUD Application EAR" (inside E37)
E55. Device "mongo" (inside E38)
E56. Device "broker" (inside E39)
E57. SystemSoftware "JBoss EAP"
E58. Artifact "lightblue-datastore.json"
E59. SystemSoftware "Mongo Database"
E60. SystemSoftware "JBoss A-MQ"
E61. TechnologyInterface "JMS"
E62. TechnologyService "J2EE Container"
E63. TechnologyService "NoSQL Database"
E64. TechnologyService "Messaging Service"

Relationships:
R1. Composition from E22 to E10
R2. Realization from E22 to E27
R3. Aggregation from E22 to E12
R4. Aggregation from E22 to E8
R5. Assignment from E4 to E27
R6. Access with accessType=Read from E27 to E33
R7. Access with accessType=Read from E27 to E34
R8. Assignment from E3 to E26
R9. Serving from E3 to E20
R10. Access with accessType=Read from E26 to E33
R11. Access with accessType=Read from E26 to E32
R12. Aggregation from E21 to E13
R13. Realization from E21 to E26
R14. Aggregation from E21 to E12
R15. Realization from E20 to E25
R16. Realization from E19 to E24
R17. Access with accessType=Read from E19 to E11
R18. Access with accessType=ReadWrite from E17 to E30
R19. Specialization from E17 to E14
R20. Assignment from E2 to E25
R21. Assignment from E1 to E24
R22. Access with accessType=ReadWrite from E8 to E29
R23. Specialization from E8 to E21
R24. Access with accessType=Write from E7 to E11 "creates"
R25. Specialization from E7 to E12
R26. Realization from E57 to E62
R27. Assignment from E37 to E58
R28. Aggregation from E37 to E57
R29. Realization from E44 to E27
R30. Assignment from E53 to E45
R31. Assignment from E53 to E54
R32. Assignment from E53 to E44
R33. Realization from E45 to E34
R34. Realization from E54 to E28
R35. Aggregation from E36 to E57
R36. Assignment from E36 to E58
R37. Realization from E42 to E25
R38. Realization from E52 to E26
R39. Assignment from E51 to E52
R40. Assignment from E51 to E42
R41. Assignment from E51 to E43
R42. Realization from E43 to E32
R43. Aggregation from E35 to E57
R44. Realization from E41 to E24
R45. Assignment from E50 to E41
R46. Serving from E61 to E18
R47. Assignment from E61 to E64
R48. Serving from E61 to E40
R49. Realization from E60 to E64
R50. Aggregation from E39 to E60
R51. Assignment from E56 to E48
R52. Realization from E48 to E31
R53. Realization from E59 to E63
R54. Aggregation from E38 to E59
R55. Realization from E46 to E29
R56. Realization from E47 to E30
R57. Assignment from E55 to E46
R58. Assignment from E55 to E47
R59. Association from E16 to E12
R60. Realization from E58 to E33
R61. Serving from E15 to E22
R62. Specialization from E18 to E15
R63. Access with accessType=Write from E18 to E31
R64. Specialization from E9 to E15
R65. Access with accessType=Read from E40 to E48
R66. Realization from E23 to E28
R67. Assignment from E5 to E28
