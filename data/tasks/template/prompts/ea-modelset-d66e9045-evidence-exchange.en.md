Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 10 relationships.
Title: evidence-exchange

Elements:
E1. ApplicationFunction "Evidence Exchange"
E2. ApplicationFunction "Routing Metadata Discovery"
E3. ApplicationFunction "Signature Creation"
E4. ApplicationFunction "Document Packaging"
E5. ApplicationFunction "Message Exchange"
E6. ApplicationFunction "Capability Lookup"
E7. DataObject "Transport Container"
E8. DataObject "Document Container" (inside E7)
E9. DataObject "Routing Metadata" (inside E7)
E10. DataObject "Signature" (inside E8)
E11. DataObject "Document" (inside E8)

Relationships:
R1. Aggregation from E1 to E4
R2. Access with accessType=Read from E1 to E9
R3. Access with accessType=Write from E1 to E7
R4. Serving from E3 to E1
R5. Access with accessType=Write from E3 to E10
R6. Serving from E5 to E1
R7. Access with accessType=Read from E5 to E7
R8. Access with accessType=Write from E4 to E8
R9. Serving from E6 to E2
R10. Access with accessType=Write from E6 to E9
