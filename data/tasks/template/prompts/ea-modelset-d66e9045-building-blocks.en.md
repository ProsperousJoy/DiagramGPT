Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 12 relationships.
Title: building-blocks

Elements:
E1. ApplicationComponent ""TOOP Connector""
E2. ApplicationFunction "Routing Metadata Discovery" (inside E1)
E3. ApplicationFunction "Data Provider Discovery" (inside E1)
E4. ApplicationFunction "Evidence Exchange" (inside E1)
E5. ApplicationFunction "Semantic Mapping" (inside E1)
E6. Grouping "eSignature DSI"
E7. Grouping "ETSI"
E8. Grouping "eDelivery DSI"
E9. Grouping "PePPOL"
E10. ApplicationFunction "Participant Lookup" (inside E9)
E11. ApplicationFunction "Document Packaging" (inside E7)
E12. ApplicationFunction "Message Exchange" (inside E8)
E13. ApplicationFunction "Capability Lookup" (inside E8)
E14. ApplicationFunction "Dynamic Service Location" (inside E8)
E15. ApplicationFunction "Signature Creation" (inside E6)
E16. ApplicationComponent "Participant Directory" (inside E9)
E17. ApplicationComponent "eSignature" (inside E6)
E18. DataObject "Document Container" (inside E7)
E19. ApplicationComponent "Access Point" (inside E8)
E20. ApplicationComponent "SMP" (inside E8)
E21. ApplicationComponent "BDXL" (inside E8)

Relationships:
R1. Aggregation from E4 to E11
R2. Serving from E12 to E4
R3. Serving from E13 to E2
R4. Serving from E14 to E2
R5. Assignment from E19 to E12
R6. Assignment from E20 to E13
R7. Assignment from E21 to E14
R8. Access with accessType=Write from E11 to E18
R9. Serving from E10 to E3
R10. Assignment from E16 to E10
R11. Serving from E15 to E4
R12. Assignment from E17 to E15
