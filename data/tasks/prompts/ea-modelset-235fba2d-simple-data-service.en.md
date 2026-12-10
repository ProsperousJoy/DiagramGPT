Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 9 relationships.
Title: Simple: Data Service

Elements:
E1. ApplicationInterface "Data REST API"
E2. ApplicationService "Data REST Resource"
E3. ApplicationComponent "Mediator"
E4. ApplicationComponent "Metadata Controller"
E5. ApplicationComponent "Controller"
E6. ApplicationComponent "CRUD Controller" (inside E5)
E7. ApplicationComponent "Mongo Metadata"
E8. ApplicationComponent "Mongo CRUD Controller" (inside E5)
E9. DataObject "Metadata"
E10. DataObject "Entity Data"
E11. Node "Mongo Database"
E12. Artifact "Metadata Collection" (inside E11)
E13. Artifact "Entity Collection" (inside E11)

Relationships:
R1. Specialization from E8 to E6
R2. Access with accessType=ReadWrite from E8 to E10
R3. Assignment from E1 to E2
R4. Realization from E3 to E2
R5. Composition from E3 to E5
R6. Aggregation from E3 to E7
R7. Realization from E12 to E9
R8. Realization from E13 to E10
R9. Access with accessType=ReadWrite from E7 to E9
