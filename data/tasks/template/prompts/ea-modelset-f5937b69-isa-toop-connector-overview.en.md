Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 12 relationships.
Title: isa-toop-connector-overview

Elements:
E1. ApplicationComponent "TOOP Connector"
E2. ApplicationFunction "Semantic Mediation" (inside E1)
E3. ApplicationFunction "Data Provider Discovery" (inside E1)
E4. ApplicationFunction "Routing Metadata Discovery" (inside E1)
E5. ApplicationFunction "Evidence Exchange" (inside E1)
E6. ApplicationComponent "PePPOL Directory"
E7. ApplicationComponent "eDelivery"
E8. ApplicationComponent "eSignature DSI"
E9. ApplicationComponent "eDocument"
E10. ApplicationFunction "Participant Lookup" (inside E6)
E11. ApplicationFunction "Dynamic Service Location" (inside E7)
E12. ApplicationFunction "Capability Lookup" (inside E7)
E13. ApplicationFunction "Message Exchange" (inside E7)
E14. ApplicationFunction "Signature Creation" (inside E8)
E15. ApplicationFunction "Document Packaging" (inside E9)
E16. ApplicationComponent "Participant Directory" (inside E6)
E17. ApplicationComponent "BDXL" (inside E7)
E18. ApplicationComponent "SMP" (inside E7)
E19. ApplicationComponent "Access Point" (inside E7)
E20. ApplicationComponent "eSignature" (inside E8)
E21. DataObject "Document Container" (inside E9)

Relationships:
R1. Aggregation from E5 to E15
R2. Assignment from E16 to E10
R3. Serving from E10 to E3
R4. Serving from E11 to E4
R5. Serving from E12 to E4
R6. Serving from E13 to E5
R7. Assignment from E18 to E12
R8. Assignment from E19 to E13
R9. Assignment from E17 to E11
R10. Access with accessType=Write from E15 to E21
R11. Serving from E14 to E5
R12. Assignment from E20 to E14
