Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: 4. Moment of Deployment

Elements:
E1. TechnologyService "Ingress"
E2. ApplicationComponent "existing application"
E3. ApplicationComponent "migration system"
E4. ApplicationComponent "migrated application"
E5. ApplicationService "retrieve schema" (inside E4)
E6. ApplicationService "finish" (inside E3)
E7. DataObject "existing schema"
E8. DataObject "migration schema"
E9. DataObject "new schema"
E10. DataObject "migration data set"
E11. DataObject "existing data set" (inside E10)
E12. DataObject "new data set" (inside E10)

Relationships:
R1. Access with accessType=ReadWrite from E2 to E11
R2. Access with accessType=Read from E5 to E7
R3. Access with accessType=ReadWrite from E3 to E10
R4. Aggregation from E5 to E5
R5. Aggregation from E5 to E5
R6. Access with accessType=Read from E5 to E8
R7. Access with accessType=Write from E6 to E10
R8. Access with accessType=ReadWrite from E4 to E12
R9. Access with accessType=Read from E5 to E9
R10. Flow from E1 to E2
