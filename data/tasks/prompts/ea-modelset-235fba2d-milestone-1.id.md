Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 54 elemen dan 56 hubungan.
Judul: Milestone 1

Elemen:
E1. ApplicationInterface "Metadata Management Application"
E2. ApplicationInterface "Metadata REST API"
E3. ApplicationInterface "Data REST API"
E4. ApplicationInterface "Data Management Application"
E5. Label "Name: lightblue Architecture File: lightblue.archimate Author: Naveen Malik IRC: nmalik Email: nmalik@redhat.com"
E6. ApplicationComponent "Mongo Metadata"
E7. ApplicationComponent "Audit Hook"
E8. ApplicationComponent "Controller"
E9. ApplicationComponent "Metadata Controller"
E10. ApplicationComponent "CRUD Controller" (di dalam E8)
E11. ApplicationComponent "Hook"
E12. ApplicationComponent "Mongo CRUD Controller" (di dalam E8)
E13. ApplicationComponent "Publish Hook"
E14. ApplicationComponent "Metadata Application"
E15. ApplicationComponent "Abstract Metadata"
E16. ApplicationComponent "Mediator"
E17. ApplicationComponent "Data Application"
E18. ApplicationService "Metadata Application"
E19. ApplicationService "Metadata REST Resource"
E20. ApplicationService "Data REST Resource"
E21. ApplicationService "Data Application"
E22. DataObject "Metadata"
E23. DataObject "Entity Data"
E24. DataObject "Published Message"
E25. DataObject "Metadata Configuration"
E26. DataObject "Datastore Configuration"
E27. DataObject "CRUD Configuration"
E28. Node "Application Server: Metadata"
E29. Node "Application Server: CRUD"
E30. Node "Mongo Database"
E31. Node "Messaging Broker"
E32. Node "Enterprise Service Bus"
E33. Artifact "Metadata Application EAR" (di dalam E28)
E34. Artifact "lightblue-metadata.json" (di dalam E28)
E35. Artifact "CRUD Service EAR" (di dalam E29)
E36. Artifact "lightblue-crud.json" (di dalam E29)
E37. Artifact "Metadata Collection" (di dalam E30)
E38. Artifact "Entity Collection" (di dalam E30)
E39. Artifact "Publish Queue" (di dalam E31)
E40. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (di dalam E32)
E41. Device "metadata" (di dalam E28)
E42. Artifact "Metadata Service EAR" (di dalam E28)
E43. Device "data" (di dalam E29)
E44. Artifact "CRUD Application EAR" (di dalam E29)
E45. Device "mongo" (di dalam E30)
E46. Device "broker" (di dalam E31)
E47. SystemSoftware "JBoss EAP"
E48. Artifact "lightblue-datastore.json"
E49. SystemSoftware "Mongo Database"
E50. SystemSoftware "JBoss A-MQ"
E51. TechnologyInterface "JMS"
E52. TechnologyService "J2EE Container"
E53. TechnologyService "NoSQL Database"
E54. TechnologyService "Messaging Service"

Hubungan:
R1. Composition dari E16 ke E8
R2. Realization dari E16 ke E20
R3. Aggregation dari E16 ke E6
R4. Assignment dari E3 ke E20
R5. Access dengan accessType=Read dari E20 ke E26
R6. Access dengan accessType=Read dari E20 ke E27
R7. Assignment dari E2 ke E19
R8. Serving dari E2 ke E14
R9. Access dengan accessType=Read dari E19 ke E25
R10. Access dengan accessType=Read dari E19 ke E26
R11. Aggregation dari E15 ke E9
R12. Realization dari E15 ke E19
R13. Realization dari E14 ke E18
R14. Access dengan accessType=ReadWrite dari E12 ke E23
R15. Specialization dari E12 ke E10
R16. Assignment dari E1 ke E18
R17. Access dengan accessType=ReadWrite dari E6 ke E22
R18. Specialization dari E6 ke E15
R19. Realization dari E47 ke E52
R20. Aggregation dari E29 ke E47
R21. Assignment dari E29 ke E48
R22. Realization dari E35 ke E20
R23. Assignment dari E43 ke E44
R24. Assignment dari E43 ke E36
R25. Assignment dari E43 ke E35
R26. Realization dari E36 ke E27
R27. Realization dari E44 ke E21
R28. Assignment dari E28 ke E48
R29. Aggregation dari E28 ke E47
R30. Realization dari E33 ke E18
R31. Realization dari E42 ke E19
R32. Assignment dari E41 ke E34
R33. Assignment dari E41 ke E33
R34. Assignment dari E41 ke E42
R35. Realization dari E34 ke E25
R36. Serving dari E51 ke E13
R37. Assignment dari E51 ke E54
R38. Serving dari E51 ke E32
R39. Realization dari E50 ke E54
R40. Aggregation dari E31 ke E50
R41. Assignment dari E46 ke E39
R42. Realization dari E39 ke E24
R43. Realization dari E49 ke E53
R44. Aggregation dari E30 ke E49
R45. Realization dari E37 ke E22
R46. Realization dari E38 ke E23
R47. Assignment dari E45 ke E37
R48. Assignment dari E45 ke E38
R49. Realization dari E48 ke E26
R50. Serving dari E11 ke E16
R51. Access dengan accessType=Write dari E13 ke E24
R52. Specialization dari E13 ke E11
R53. Specialization dari E7 ke E11
R54. Access dengan accessType=Read dari E32 ke E39
R55. Realization dari E17 ke E21
R56. Assignment dari E4 ke E21
