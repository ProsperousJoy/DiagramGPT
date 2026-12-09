Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 54 elements and 56 relationships.
Title: Milestone 1

Elements:
E1. ApplicationInterface "Metadata Management Application"
E2. ApplicationInterface "Metadata REST API"
E3. ApplicationInterface "Data REST API"
E4. ApplicationInterface "Data Management Application"
E5. Label "Name: lightblue Architecture File: lightblue.archimate Author: Naveen Malik IRC: nmalik Email: nmalik@redhat.com"
E6. ApplicationComponent "Mongo Metadata"
E7. ApplicationComponent "Audit Hook"
E8. ApplicationComponent "Controller"
E9. ApplicationComponent "Metadata Controller"
E10. ApplicationComponent "CRUD Controller" (inside E8)
E11. ApplicationComponent "Hook"
E12. ApplicationComponent "Mongo CRUD Controller" (inside E8)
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
E33. Artifact "Metadata Application EAR" (inside E28)
E34. Artifact "lightblue-metadata.json" (inside E28)
E35. Artifact "CRUD Service EAR" (inside E29)
E36. Artifact "lightblue-crud.json" (inside E29)
E37. Artifact "Metadata Collection" (inside E30)
E38. Artifact "Entity Collection" (inside E30)
E39. Artifact "Publish Queue" (inside E31)
E40. Label "ESB details are not captured here, the intent of this block is to show the interaction only." (inside E32)
E41. Device "metadata" (inside E28)
E42. Artifact "Metadata Service EAR" (inside E28)
E43. Device "data" (inside E29)
E44. Artifact "CRUD Application EAR" (inside E29)
E45. Device "mongo" (inside E30)
E46. Device "broker" (inside E31)
E47. SystemSoftware "JBoss EAP"
E48. Artifact "lightblue-datastore.json"
E49. SystemSoftware "Mongo Database"
E50. SystemSoftware "JBoss A-MQ"
E51. TechnologyInterface "JMS"
E52. TechnologyService "J2EE Container"
E53. TechnologyService "NoSQL Database"
E54. TechnologyService "Messaging Service"

Relationships:
R1. Composition from E16 to E8
R2. Realization from E16 to E20
R3. Aggregation from E16 to E6
R4. Assignment from E3 to E20
R5. Access with accessType=Read from E20 to E26
R6. Access with accessType=Read from E20 to E27
R7. Assignment from E2 to E19
R8. Serving from E2 to E14
R9. Access with accessType=Read from E19 to E25
R10. Access with accessType=Read from E19 to E26
R11. Aggregation from E15 to E9
R12. Realization from E15 to E19
R13. Realization from E14 to E18
R14. Access with accessType=ReadWrite from E12 to E23
R15. Specialization from E12 to E10
R16. Assignment from E1 to E18
R17. Access with accessType=ReadWrite from E6 to E22
R18. Specialization from E6 to E15
R19. Realization from E47 to E52
R20. Aggregation from E29 to E47
R21. Assignment from E29 to E48
R22. Realization from E35 to E20
R23. Assignment from E43 to E44
R24. Assignment from E43 to E36
R25. Assignment from E43 to E35
R26. Realization from E36 to E27
R27. Realization from E44 to E21
R28. Assignment from E28 to E48
R29. Aggregation from E28 to E47
R30. Realization from E33 to E18
R31. Realization from E42 to E19
R32. Assignment from E41 to E34
R33. Assignment from E41 to E33
R34. Assignment from E41 to E42
R35. Realization from E34 to E25
R36. Serving from E51 to E13
R37. Assignment from E51 to E54
R38. Serving from E51 to E32
R39. Realization from E50 to E54
R40. Aggregation from E31 to E50
R41. Assignment from E46 to E39
R42. Realization from E39 to E24
R43. Realization from E49 to E53
R44. Aggregation from E30 to E49
R45. Realization from E37 to E22
R46. Realization from E38 to E23
R47. Assignment from E45 to E37
R48. Assignment from E45 to E38
R49. Realization from E48 to E26
R50. Serving from E11 to E16
R51. Access with accessType=Write from E13 to E24
R52. Specialization from E13 to E11
R53. Specialization from E7 to E11
R54. Access with accessType=Read from E32 to E39
R55. Realization from E17 to E21
R56. Assignment from E4 to E21
