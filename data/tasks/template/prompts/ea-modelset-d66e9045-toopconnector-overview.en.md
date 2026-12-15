Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 17 relationships.
Title: toopconnector-overview

Elements:
E1. BusinessInteraction "Cross-Border Public eService Delivery"
E2. BusinessInteraction "Identify and Authenticate User" (inside E1)
E3. BusinessInteraction "Manage User Request to Retrieve Evidence" (inside E1)
E4. BusinessInteraction "Manage User Consent to Retrieve Personal Data" (inside E1)
E5. BusinessInteraction "Find and Retrieve Evidence" (inside E1)
E6. BusinessInteraction "Review and Process Evidence" (inside E1)
E7. ApplicationComponent ""TOOP Connector""
E8. ApplicationFunction "Semantic Mapping" (inside E7)
E9. ApplicationFunction "Evidence Exchange" (inside E7)
E10. ApplicationFunction "Routing Metadata Discovery" (inside E7)
E11. ApplicationFunction "Data Provider Discovery" (inside E7)
E12. Grouping "eSignature DSI"
E13. Grouping "ETSI"
E14. Grouping "eDelivery DSI"
E15. Grouping "PePPOL"
E16. ApplicationFunction "Document Packaging" (inside E13)
E17. ApplicationFunction "Message Exchange" (inside E14)
E18. ApplicationFunction "Capability Lookup" (inside E14)
E19. ApplicationFunction "Dynamic Service Location" (inside E14)
E20. ApplicationFunction "Participant Lookup" (inside E15)
E21. ApplicationFunction "Signature Creation" (inside E12)
E22. ApplicationComponent "eSignature" (inside E12)
E23. DataObject "Document Container" (inside E13)
E24. ApplicationComponent "Access Point" (inside E14)
E25. ApplicationComponent "SMP" (inside E14)
E26. ApplicationComponent "BDXL" (inside E14)
E27. ApplicationComponent "Participant Directory" (inside E15)

Relationships:
R1. Flow from E2 to E3
R2. Flow from E3 to E4
R3. Flow from E4 to E5
R4. Flow from E5 to E6
R5. Realization from E7 to E5
R6. Aggregation from E9 to E16
R7. Serving from E17 to E9
R8. Serving from E18 to E10
R9. Serving from E19 to E10
R10. Assignment from E24 to E17
R11. Assignment from E25 to E18
R12. Assignment from E26 to E19
R13. Access with accessType=Write from E16 to E23
R14. Serving from E20 to E11
R15. Assignment from E27 to E20
R16. Serving from E21 to E9
R17. Assignment from E22 to E21
