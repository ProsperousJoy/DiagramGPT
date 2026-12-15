Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 12 relationships.
Title: routing-metadata-realization

Elements:
E1. ApplicationFunction "Evidence Exchange"
E2. ApplicationFunction "Routing Metadata Discovery"
E3. ApplicationFunction "Data Provider Discovery"
E4. DataObject "Transport Container"
E5. ApplicationFunction "Capability Lookup"
E6. ApplicationFunction "Dynamic Service Location"
E7. ApplicationFunction "Participant Lookup"
E8. ApplicationFunction "Document Packaging"
E9. DataObject "Routing Metadata" (inside E4)
E10. DataObject "Capability Service Location"
E11. DataObject "Participant Identifier"
E12. DataObject "Document Container" (inside E4)

Relationships:
R1. Serving from E5 to E2
R2. Access with accessType=Write from E5 to E9
R3. Access with accessType=Read from E5 to E10
R4. Access with accessType=Read from E5 to E11
R5. Serving from E6 to E2
R6. Access with accessType=Write from E6 to E10
R7. Aggregation from E1 to E8
R8. Access with accessType=Read from E1 to E9
R9. Access with accessType=Write from E1 to E4
R10. Access with accessType=Write from E8 to E12
R11. Serving from E7 to E3
R12. Access with accessType=Write from E7 to E11
