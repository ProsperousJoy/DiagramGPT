Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 64 elemen dan 67 hubungan.
Judul: Milestone 2

Elemen:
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
E14. ApplicationComponent "CRUD Controller" (di dalam E10)
E15. ApplicationComponent "Hook"
E16. Gap "MS2: Docs"
E17. ApplicationComponent "Mongo CRUD Controller" (di dalam E10)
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
E41. Artifact "Swagger WAR" (di dalam E35)
E42. Artifact "Metadata Application EAR" (di dalam E36)
E43. Artifact "lightblue-metadata.json" (di dalam E36)
E44. Artifact "CRUD Service EAR" (di dalam E37)
E45. Artifact "lightblue-crud.json" (di dalam E37)
E46. Artifact "Metadata Collection" (di dalam E38)
E47. Artifact "Entity Collection" (di dalam E38)
E48. Artifact "Publish Queue" (di dalam E39)
E49. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (di dalam E40)
E50. Device "swagger" (di dalam E35)
E51. Device "metadata" (di dalam E36)
E52. Artifact "Metadata Service EAR" (di dalam E36)
E53. Device "data" (di dalam E37)
E54. Artifact "CRUD Application EAR" (di dalam E37)
E55. Device "mongo" (di dalam E38)
E56. Device "broker" (di dalam E39)
E57. SystemSoftware "JBoss EAP"
E58. Artifact "lightblue-datastore.json"
E59. SystemSoftware "Mongo Database"
E60. SystemSoftware "JBoss A-MQ"
E61. TechnologyInterface "JMS"
E62. TechnologyService "J2EE Container"
E63. TechnologyService "NoSQL Database"
E64. TechnologyService "Messaging Service"

Hubungan:
R1. Composition dari E22 ke E10
R2. Realization dari E22 ke E27
R3. Aggregation dari E22 ke E12
R4. Aggregation dari E22 ke E8
R5. Assignment dari E4 ke E27
R6. Access dengan accessType=Read dari E27 ke E33
R7. Access dengan accessType=Read dari E27 ke E34
R8. Assignment dari E3 ke E26
R9. Serving dari E3 ke E20
R10. Access dengan accessType=Read dari E26 ke E33
R11. Access dengan accessType=Read dari E26 ke E32
R12. Aggregation dari E21 ke E13
R13. Realization dari E21 ke E26
R14. Aggregation dari E21 ke E12
R15. Realization dari E20 ke E25
R16. Realization dari E19 ke E24
R17. Access dengan accessType=Read dari E19 ke E11
R18. Access dengan accessType=ReadWrite dari E17 ke E30
R19. Specialization dari E17 ke E14
R20. Assignment dari E2 ke E25
R21. Assignment dari E1 ke E24
R22. Access dengan accessType=ReadWrite dari E8 ke E29
R23. Specialization dari E8 ke E21
R24. Access dengan accessType=Write dari E7 ke E11 "creates"
R25. Specialization dari E7 ke E12
R26. Realization dari E57 ke E62
R27. Assignment dari E37 ke E58
R28. Aggregation dari E37 ke E57
R29. Realization dari E44 ke E27
R30. Assignment dari E53 ke E45
R31. Assignment dari E53 ke E54
R32. Assignment dari E53 ke E44
R33. Realization dari E45 ke E34
R34. Realization dari E54 ke E28
R35. Aggregation dari E36 ke E57
R36. Assignment dari E36 ke E58
R37. Realization dari E42 ke E25
R38. Realization dari E52 ke E26
R39. Assignment dari E51 ke E52
R40. Assignment dari E51 ke E42
R41. Assignment dari E51 ke E43
R42. Realization dari E43 ke E32
R43. Aggregation dari E35 ke E57
R44. Realization dari E41 ke E24
R45. Assignment dari E50 ke E41
R46. Serving dari E61 ke E18
R47. Assignment dari E61 ke E64
R48. Serving dari E61 ke E40
R49. Realization dari E60 ke E64
R50. Aggregation dari E39 ke E60
R51. Assignment dari E56 ke E48
R52. Realization dari E48 ke E31
R53. Realization dari E59 ke E63
R54. Aggregation dari E38 ke E59
R55. Realization dari E46 ke E29
R56. Realization dari E47 ke E30
R57. Assignment dari E55 ke E46
R58. Assignment dari E55 ke E47
R59. Association dari E16 ke E12
R60. Realization dari E58 ke E33
R61. Serving dari E15 ke E22
R62. Specialization dari E18 ke E15
R63. Access dengan accessType=Write dari E18 ke E31
R64. Specialization dari E9 ke E15
R65. Access dengan accessType=Read dari E40 ke E48
R66. Realization dari E23 ke E28
R67. Assignment dari E5 ke E28
