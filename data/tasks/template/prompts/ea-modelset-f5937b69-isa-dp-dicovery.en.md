Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 6 relationships.
Title: isa-dp-dicovery

Elements:
E1. DataObject "DP Lookup Criteria"
E2. DataObject "DP Information"
E3. ApplicationFunction "Data Provider Discovery"
E4. ApplicationFunction "Participant Lookup"
E5. DataObject "Participant Information"
E6. ApplicationComponent "Participant Directory"

Relationships:
R1. Access with accessType=Write from E3 to E2
R2. Access with accessType=Read from E3 to E1
R3. Serving from E4 to E3
R4. Access with accessType=Write from E4 to E5
R5. Assignment from E6 to E4
R6. Specialization from E2 to E5
