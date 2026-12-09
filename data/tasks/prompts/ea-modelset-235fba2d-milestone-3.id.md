Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 66 elemen dan 69 hubungan.
Judul: Milestone 3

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
E43. Artifact "Swagger WAR" (di dalam E37)
E44. Artifact "Metadata Application EAR" (di dalam E38)
E45. Artifact "lightblue-metadata.json" (di dalam E38)
E46. Artifact "CRUD Service EAR" (di dalam E39)
E47. Artifact "lightblue-crud.json" (di dalam E39)
E48. Artifact "Metadata Collection" (di dalam E40)
E49. Artifact "Entity Collection" (di dalam E40)
E50. Artifact "Publish Queue" (di dalam E41)
E51. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (di dalam E42)
E52. Device "swagger" (di dalam E37)
E53. Device "metadata" (di dalam E38)
E54. Artifact "Metadata Service EAR" (di dalam E38)
E55. Device "data" (di dalam E39)
E56. Artifact "CRUD Application EAR" (di dalam E39)
E57. Device "mongo" (di dalam E40)
E58. Device "broker" (di dalam E41)
E59. SystemSoftware "JBoss EAP"
E60. Artifact "lightblue-datastore.json"
E61. SystemSoftware "Mongo Database"
E62. SystemSoftware "JBoss A-MQ"
E63. TechnologyInterface "JMS"
E64. TechnologyService "J2EE Container"
E65. TechnologyService "NoSQL Database"
E66. TechnologyService "Messaging Service"

Hubungan:
R1. Composition dari E24 ke E11
R2. Realization dari E24 ke E29
R3. Aggregation dari E24 ke E13
R4. Aggregation dari E24 ke E9
R5. Assignment dari E4 ke E29
R6. Access dengan accessType=Read dari E29 ke E35
R7. Access dengan accessType=Read dari E29 ke E36
R8. Assignment dari E3 ke E28
R9. Serving dari E3 ke E22
R10. Access dengan accessType=Read dari E28 ke E34
R11. Access dengan accessType=Read dari E28 ke E35
R12. Aggregation dari E23 ke E13
R13. Realization dari E23 ke E28
R14. Aggregation dari E23 ke E14
R15. Realization dari E22 ke E27
R16. Access dengan accessType=Read dari E21 ke E12
R17. Realization dari E21 ke E26
R18. Serving dari E15 ke E16
R19. Access dengan accessType=ReadWrite dari E19 ke E32
R20. Specialization dari E19 ke E15
R21. Assignment dari E2 ke E27
R22. Assignment dari E1 ke E26
R23. Access dengan accessType=ReadWrite dari E9 ke E31
R24. Specialization dari E9 ke E23
R25. Access dengan accessType=Write dari E8 ke E12 "creates"
R26. Specialization dari E8 ke E13
R27. Realization dari E59 ke E64
R28. Aggregation dari E39 ke E59
R29. Assignment dari E39 ke E60
R30. Realization dari E46 ke E29
R31. Assignment dari E55 ke E47
R32. Assignment dari E55 ke E56
R33. Assignment dari E55 ke E46
R34. Realization dari E47 ke E36
R35. Realization dari E56 ke E30
R36. Aggregation dari E38 ke E59
R37. Assignment dari E38 ke E60
R38. Realization dari E44 ke E27
R39. Realization dari E54 ke E28
R40. Assignment dari E53 ke E44
R41. Assignment dari E53 ke E45
R42. Assignment dari E53 ke E54
R43. Realization dari E45 ke E34
R44. Aggregation dari E37 ke E59
R45. Realization dari E43 ke E26
R46. Assignment dari E52 ke E43
R47. Serving dari E63 ke E20
R48. Serving dari E63 ke E42
R49. Assignment dari E63 ke E66
R50. Realization dari E62 ke E66
R51. Aggregation dari E41 ke E62
R52. Assignment dari E58 ke E50
R53. Realization dari E50 ke E33
R54. Realization dari E61 ke E65
R55. Aggregation dari E40 ke E61
R56. Realization dari E48 ke E31
R57. Realization dari E49 ke E32
R58. Assignment dari E57 ke E49
R59. Assignment dari E57 ke E48
R60. Association dari E18 ke E13
R61. Association dari E7 ke E16
R62. Realization dari E60 ke E35
R63. Serving dari E17 ke E24
R64. Access dengan accessType=Write dari E20 ke E33
R65. Specialization dari E20 ke E17
R66. Specialization dari E10 ke E17
R67. Access dengan accessType=Read dari E42 ke E50
R68. Realization dari E25 ke E30
R69. Assignment dari E5 ke E30
