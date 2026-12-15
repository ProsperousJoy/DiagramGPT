Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 2 relationships.
Title: 03 Immutable Microservices 01

Elements:
E1. Node "Server (Ubuntu, RedHat, etc)"
E2. ApplicationService "Reverse Proxy" (inside E1)
E3. ApplicationComponent "Microservice 01" (inside E1)
E4. DataObject "DB" (inside E1)
E5. DataObject "FS" (inside E1)

Relationships:
R1. Serving from E2 to E3
R2. Access with accessType=Write from E3 to E4
