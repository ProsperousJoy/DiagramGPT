Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 2 relationships.
Title: 01 Mutable Server

Elements:
E1. Node "Server (Ubuntu, RedHat, etc)"
E2. ApplicationComponent "Server" (inside E1)
E3. DataObject "DB" (inside E1)
E4. DataObject "FS" (inside E1)

Relationships:
R1. Access with accessType=Write from E2 to E3
R2. Access with accessType=Write from E2 to E4
