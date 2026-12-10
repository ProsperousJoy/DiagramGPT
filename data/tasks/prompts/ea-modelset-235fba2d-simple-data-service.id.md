Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 9 hubungan.
Judul: Simple: Data Service

Elemen:
E1. ApplicationInterface "Data REST API"
E2. ApplicationService "Data REST Resource"
E3. ApplicationComponent "Mediator"
E4. ApplicationComponent "Metadata Controller"
E5. ApplicationComponent "Controller"
E6. ApplicationComponent "CRUD Controller" (di dalam E5)
E7. ApplicationComponent "Mongo Metadata"
E8. ApplicationComponent "Mongo CRUD Controller" (di dalam E5)
E9. DataObject "Metadata"
E10. DataObject "Entity Data"
E11. Node "Mongo Database"
E12. Artifact "Metadata Collection" (di dalam E11)
E13. Artifact "Entity Collection" (di dalam E11)

Hubungan:
R1. Specialization dari E8 ke E6
R2. Access dengan accessType=ReadWrite dari E8 ke E10
R3. Assignment dari E1 ke E2
R4. Realization dari E3 ke E2
R5. Composition dari E3 ke E5
R6. Aggregation dari E3 ke E7
R7. Realization dari E12 ke E9
R8. Realization dari E13 ke E10
R9. Access dengan accessType=ReadWrite dari E7 ke E9
