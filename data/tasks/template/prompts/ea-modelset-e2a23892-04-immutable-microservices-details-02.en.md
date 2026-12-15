Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 5 relationships.
Title: 04 Immutable Microservices Details 02

Elements:
E1. Node "CoreOS"
E2. ApplicationService "Reverse Proxy" (inside E1)
E3. ApplicationComponent "Docker 01" (inside E1)
E4. DataObject "DB" (inside E1)
E5. DataObject "FS" (inside E1)
E6. ApplicationService "SystemD" (inside E1)
E7. DataObject "ETCD" (inside E1)
E8. ApplicationService "ConfigD" (inside E1)

Relationships:
R1. Access with accessType=Write from E8 to E7
R2. Flow from E8 to E2
R3. Serving from E6 to E3
R4. Access with accessType=Write from E6 to E7
R5. Access with accessType=Write from E3 to E4
