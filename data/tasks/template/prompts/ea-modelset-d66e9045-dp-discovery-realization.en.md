Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 8 relationships.
Title: dp-discovery-realization

Elements:
E1. ApplicationFunction "Data Provider Discovery"
E2. ApplicationFunction "Routing Metadata Discovery"
E3. ApplicationFunction "Participant Lookup"
E4. ApplicationFunction "Capability Lookup"
E5. DataObject "Participant Identifier"
E6. DataObject "Routing Metadata"
E7. ApplicationComponent "Participant Directory"
E8. ApplicationComponent "SMP"

Relationships:
R1. Assignment from E8 to E4
R2. Access with accessType=Read from E8 to E5
R3. Assignment from E7 to E3
R4. Serving from E3 to E1
R5. Access with accessType=Write from E3 to E5
R6. Serving from E4 to E2
R7. Access with accessType=Write from E4 to E6
R8. Access with accessType=Read from E4 to E5
