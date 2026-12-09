Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 4 elements and 3 relationships.
Title: dp-discovery

Elements:
E1. ApplicationFunction "Data Provider Discovery"
E2. ApplicationFunction "Participant Lookup"
E3. DataObject "Participant Identifier"
E4. ApplicationComponent "Participant Directory"

Relationships:
R1. Assignment from E4 to E2
R2. Serving from E2 to E1
R3. Access with accessType=Write from E2 to E3
