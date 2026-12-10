Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 23 relationships.
Title: isa-toop-connector-interactions

Elements:
E1. DataObject "Evidence Request"
E2. DataObject "Evidence"
E3. DataObject "DP Lookup Criteria"
E4. DataObject "DP Information"
E5. DataObject "DP Routing Metadata"
E6. DataObject "Evidence Document"
E7. ApplicationFunction "Data Provider Discovery"
E8. ApplicationFunction "Routing Metadata Discovery"
E9. ApplicationFunction "Evidence Exchange"
E10. ApplicationFunction "Participant Lookup"
E11. ApplicationFunction "Capability Lookup"
E12. ApplicationFunction "Signature Creation"
E13. ApplicationFunction "Document Packaging"
E14. ApplicationFunction "Message Exchange"
E15. DataObject "Transport Container"
E16. DataObject "Participant Information"
E17. DataObject "Routing Metadata" (inside E15)
E18. DataObject "Document Container" (inside E15)
E19. DataObject "Signature" (inside E18)
E20. DataObject "Document" (inside E18)

Relationships:
R1. Access with accessType=Write from E7 to E4
R2. Access with accessType=Read from E7 to E3
R3. Access with accessType=Read from E8 to E4
R4. Access with accessType=Write from E8 to E5
R5. Access with accessType=Read from E9 to E6
R6. Access with accessType=Read from E9 to E5
R7. Aggregation from E9 to E13
R8. Access with accessType=Write from E9 to E15
R9. Specialization from E4 to E16
R10. Specialization from E6 to E20
R11. Specialization from E5 to E17
R12. Serving from E10 to E7
R13. Access with accessType=Write from E10 to E16
R14. Serving from E11 to E8
R15. Access with accessType=Read from E11 to E16
R16. Access with accessType=Write from E11 to E17
R17. Serving from E14 to E9
R18. Access with accessType=Read from E14 to E15
R19. Serving from E12 to E9
R20. Access with accessType=Write from E12 to E19
R21. Access with accessType=Write from E13 to E18
R22. Specialization from E2 to E6
R23. Specialization from E1 to E6
