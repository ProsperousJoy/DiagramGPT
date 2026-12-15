Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 5 elements and 3 relationships.
Title: 02 Immutable Servers 02

Elements:
E1. Node "Server (Ubuntu, RedHat, etc)"
E2. ApplicationService "Reverse Proxy" (inside E1)
E3. ApplicationComponent "Server" (inside E1)
E4. DataObject "DB" (inside E1)
E5. DataObject "FS" (inside E1)

Relationships:
R1. Access with accessType=Write from E3 to E4
R2. Access with accessType=Write from E3 to E5
R3. Serving from E2 to E3
