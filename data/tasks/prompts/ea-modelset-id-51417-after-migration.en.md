Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 3 relationships.
Title: After migration

Elements:
E1. TechnologyService "Ingress"
E2. ApplicationComponent "migrated application"
E3. ApplicationService "retrieve schema" (inside E2)
E4. DataObject "new data set"
E5. DataObject "new schema"

Relationships:
R1. Access with accessType=ReadWrite from E2 to E4
R2. Access with accessType=Read from E3 to E5
R3. Flow from E1 to E2
