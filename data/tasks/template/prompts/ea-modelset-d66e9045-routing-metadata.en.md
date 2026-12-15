Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 7 relationships.
Title: routing-metadata

Elements:
E1. ApplicationFunction "Routing Metadata Discovery"
E2. ApplicationFunction "Capability Lookup"
E3. ApplicationFunction "Dynamic Service Location"
E4. DataObject "Routing Metadata"
E5. DataObject "Capability Service Location"
E6. ApplicationComponent "SMP"
E7. ApplicationComponent "BDXL"

Relationships:
R1. Serving from E2 to E1
R2. Access with accessType=Write from E2 to E4
R3. Access with accessType=Read from E2 to E5
R4. Assignment from E7 to E3
R5. Assignment from E6 to E2
R6. Serving from E3 to E1
R7. Access with accessType=Write from E3 to E5
