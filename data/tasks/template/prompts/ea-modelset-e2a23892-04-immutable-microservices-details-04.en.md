Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 8 relationships.
Title: 04 Immutable Microservices Details 04

Elements:
E1. Node "CoreOS"
E2. ApplicationService "Reverse Proxy" (inside E1)
E3. ApplicationComponent "Docker 01" (inside E1)
E4. ApplicationComponent "Docker 03" (inside E1)
E5. ApplicationComponent "Docker 02" (inside E1)
E6. DataObject "DB" (inside E1)
E7. DataObject "FS" (inside E1)
E8. ApplicationService "SystemD" (inside E1)
E9. DataObject "ETCD" (inside E1)
E10. ApplicationService "ConfigD" (inside E1)

Relationships:
R1. Access with accessType=Write from E10 to E9
R2. Flow from E10 to E2
R3. Access with accessType=Write from E8 to E9
R4. Serving from E8 to E4
R5. Access with accessType=Write from E3 to E6
R6. Access with accessType=Write from E5 to E7
R7. Access with accessType=Write from E4 to E6
R8. Access with accessType=Write from E4 to E7
