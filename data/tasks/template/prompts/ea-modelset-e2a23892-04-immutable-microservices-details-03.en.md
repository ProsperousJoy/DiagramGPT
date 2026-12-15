Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 6 relationships.
Title: 04 Immutable Microservices Details 03

Elements:
E1. Node "CoreOS"
E2. ApplicationService "Reverse Proxy" (inside E1)
E3. ApplicationComponent "Docker 01" (inside E1)
E4. ApplicationComponent "Docker 02" (inside E1)
E5. DataObject "DB" (inside E1)
E6. DataObject "FS" (inside E1)
E7. ApplicationService "SystemD" (inside E1)
E8. DataObject "ETCD" (inside E1)
E9. ApplicationService "ConfigD" (inside E1)

Relationships:
R1. Access with accessType=Write from E9 to E8
R2. Flow from E9 to E2
R3. Access with accessType=Write from E7 to E8
R4. Serving from E7 to E4
R5. Access with accessType=Write from E3 to E5
R6. Access with accessType=Write from E4 to E6
