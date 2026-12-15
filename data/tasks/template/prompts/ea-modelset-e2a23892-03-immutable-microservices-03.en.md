Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 7 relationships.
Title: 03 Immutable Microservices 03

Elements:
E1. Node "Server (Ubuntu, RedHat, etc)"
E2. ApplicationService "Reverse Proxy" (inside E1)
E3. ApplicationComponent "Microservice 01" (inside E1)
E4. ApplicationComponent "Microservice 03" (inside E1)
E5. ApplicationComponent "Microservice 02" (inside E1)
E6. DataObject "DB" (inside E1)
E7. DataObject "FS" (inside E1)

Relationships:
R1. Serving from E2 to E3
R2. Serving from E2 to E4
R3. Serving from E2 to E5
R4. Access with accessType=Write from E3 to E6
R5. Access with accessType=Write from E5 to E7
R6. Access with accessType=Write from E4 to E6
R7. Access with accessType=Write from E4 to E7
