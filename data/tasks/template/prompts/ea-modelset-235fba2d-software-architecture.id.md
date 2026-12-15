Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 26 elemen dan 28 hubungan.
Judul: Software Architecture

Elemen:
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

Hubungan:
R1. Realization dari E12 ke E10
R2. Serving dari E12 ke E16
R3. Aggregation dari E12 ke E18
R4. Composition dari E12 ke E15
R5. Aggregation dari E12 ke E14
R6. Assignment dari E8 ke E10
R7. Serving dari E8 ke E6
R8. Assignment dari E7 ke E9
R9. Serving dari E7 ke E5
R10. Realization dari E11 ke E9
R11. Realization dari E5 ke E3
R12. Assignment dari E1 ke E3
R13. Specialization dari E14 ke E11
R14. Aggregation dari E14 ke E18
R15. Serving dari E13 ke E12
R16. Specialization dari E16 ke E13
R17. Realization dari E6 ke E4
R18. Assignment dari E2 ke E4
R19. Serving dari E23 ke E19
R20. Serving dari E23 ke E14
R21. Serving dari E24 ke E20
R22. Serving dari E22 ke E18
R23. Specialization dari E17 ke E13
R24. Serving dari E26 ke E17
R25. Specialization dari E20 ke E15
R26. Specialization dari E19 ke E15
R27. Specialization dari E21 ke E15
R28. Serving dari E25 ke E21
