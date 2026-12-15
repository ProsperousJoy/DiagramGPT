Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 14 relationships.
Title: isa-evidence-exchange

Elements:
E1. DataObject "Evidence Request"
E2. DataObject "Evidence"
E3. DataObject "Evidence Document"
E4. ApplicationFunction "Evidence Exchange"
E5. ApplicationFunction "Signature Creation"
E6. ApplicationFunction "Document Packaging"
E7. ApplicationFunction "Message Exchange"
E8. DataObject "Transport Container"
E9. ApplicationComponent "eSignature"
E10. DataObject "Document Container" (inside E8)
E11. ApplicationComponent "Access Point"
E12. DataObject "Signature" (inside E10)
E13. DataObject "Document" (inside E10)
E14. ApplicationInterface "Backend Interface"
E15. DataObject "Routing Metadata" (inside E8)

Relationships:
R1. Aggregation from E4 to E6
R2. Access with accessType=Write from E4 to E8
R3. Access with accessType=Read from E4 to E3
R4. Serving from E5 to E4
R5. Access with accessType=Write from E5 to E12
R6. Access with accessType=Write from E6 to E10
R7. Serving from E7 to E4
R8. Access with accessType=Read from E7 to E8
R9. Assignment from E9 to E5
R10. Assignment from E11 to E7
R11. Composition from E11 to E14
R12. Specialization from E2 to E3
R13. Specialization from E1 to E3
R14. Specialization from E3 to E13
