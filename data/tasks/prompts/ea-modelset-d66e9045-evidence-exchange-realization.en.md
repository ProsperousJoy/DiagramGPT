Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 10 relationships.
Title: evidence-exchange-realization

Elements:
E1. ApplicationFunction "Evidence Exchange"
E2. ApplicationFunction "Signature Creation"
E3. ApplicationFunction "Document Packaging"
E4. ApplicationFunction "Message Exchange"
E5. DataObject "Transport Container"
E6. ApplicationComponent "eSignature"
E7. ApplicationComponent "Access Point"
E8. ApplicationInterface "Backend Interface"
E9. DataObject "Document Container" (inside E5)
E10. DataObject "Signature" (inside E9)
E11. DataObject "Document" (inside E9)
E12. DataObject "Routing Metadata" (inside E5)

Relationships:
R1. Aggregation from E1 to E3
R2. Access with accessType=Write from E1 to E5
R3. Serving from E2 to E1
R4. Access with accessType=Write from E2 to E10
R5. Serving from E4 to E1
R6. Access with accessType=Read from E4 to E5
R7. Access with accessType=Write from E3 to E9
R8. Assignment from E7 to E4
R9. Composition from E7 to E8
R10. Assignment from E6 to E2
