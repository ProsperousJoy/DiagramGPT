Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 10 relationships.
Title: isa-routing-discovery

Elements:
E1. DataObject "DP Routing Metadata"
E2. DataObject "DP Information"
E3. ApplicationFunction "Routing Metadata Discovery"
E4. ApplicationFunction "Capability Lookup"
E5. ApplicationFunction "Dynamic Service Location"
E6. DataObject "Routing Metadata"
E7. DataObject "Capability Service Location"
E8. ApplicationComponent "SMP"
E9. ApplicationComponent "BDXL"

Relationships:
R1. Access with accessType=Read from E3 to E2
R2. Access with accessType=Write from E3 to E1
R3. Serving from E4 to E3
R4. Access with accessType=Write from E4 to E6
R5. Access with accessType=Read from E4 to E7
R6. Serving from E5 to E3
R7. Access with accessType=Write from E5 to E7
R8. Assignment from E8 to E4
R9. Assignment from E9 to E5
R10. Specialization from E1 to E6
