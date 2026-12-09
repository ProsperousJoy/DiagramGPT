Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 28 relationships.
Title: Software Architecture

Elements:
E1. ApplicationInterface "Metadata Management Application"
E2. ApplicationInterface "Data Management Application"
E3. ApplicationService "Metadata Application"
E4. ApplicationService "Data Application"
E5. ApplicationComponent "Metadata Application"
E6. ApplicationComponent "Data Application"
E7. ApplicationInterface "Metadata REST API"
E8. ApplicationInterface "Data REST API"
E9. ApplicationService "Metadata REST Resource"
E10. ApplicationService "Data REST Resource"
E11. ApplicationComponent "Abstract Metadata"
E12. ApplicationComponent "Mediator"
E13. ApplicationComponent "Hook"
E14. ApplicationComponent "Mongo Metadata"
E15. ApplicationComponent "CRUD Controller"
E16. ApplicationComponent "Audit Hook"
E17. ApplicationComponent "Publish Hook"
E18. ApplicationComponent "Servo + Hystrix"
E19. ApplicationComponent "Mongo CRUD Controller"
E20. ApplicationComponent "RDBMS CRUD Controller"
E21. ApplicationComponent "LDAP CRUD Controller"
E22. ApplicationService "Graphite"
E23. ApplicationService "Mongo Database"
E24. ApplicationService "Relational Database"
E25. ApplicationService "LDAP"
E26. ApplicationService "Message Broker"

Relationships:
R1. Realization from E12 to E10
R2. Serving from E12 to E16
R3. Aggregation from E12 to E18
R4. Composition from E12 to E15
R5. Aggregation from E12 to E14
R6. Assignment from E8 to E10
R7. Serving from E8 to E6
R8. Assignment from E7 to E9
R9. Serving from E7 to E5
R10. Realization from E11 to E9
R11. Realization from E5 to E3
R12. Assignment from E1 to E3
R13. Specialization from E14 to E11
R14. Aggregation from E14 to E18
R15. Serving from E13 to E12
R16. Specialization from E16 to E13
R17. Realization from E6 to E4
R18. Assignment from E2 to E4
R19. Serving from E23 to E19
R20. Serving from E23 to E14
R21. Serving from E24 to E20
R22. Serving from E22 to E18
R23. Specialization from E17 to E13
R24. Serving from E26 to E17
R25. Specialization from E20 to E15
R26. Specialization from E19 to E15
R27. Specialization from E21 to E15
R28. Serving from E25 to E21
