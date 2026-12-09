Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 26 elements and 15 relationships.
Title: isa-dp-overview

Elements:
E1. BusinessRole "Data Provider"
E2. BusinessFunction "Evidence Provisioning"
E3. BusinessFunction "Legal Control" (inside E2)
E4. BusinessFunction "User Authorization" (inside E2)
E5. BusinessFunction "Evidence Extraction" (inside E2)
E6. BusinessFunction "Evidence Transmission" (inside E2)
E7. BusinessInteraction "Evidence Request Exchange"
E8. ApplicationComponent "TOOP User Management"
E9. ApplicationComponent "TOOP Connector"
E10. ApplicationFunction "Record Matching" (inside E8)
E11. ApplicationFunction "Semantic Mediation" (inside E9)
E12. ApplicationFunction "Routing Metadata Discovery" (inside E9)
E13. ApplicationFunction "Evidence Exchange" (inside E9)
E14. ApplicationComponent "eDelivery"
E15. ApplicationComponent "eSignature DSI"
E16. ApplicationComponent "eDocument"
E17. ApplicationFunction "Capability Lookup" (inside E14)
E18. ApplicationFunction "Dynamic Service Location" (inside E14)
E19. ApplicationFunction "Message Exchange" (inside E14)
E20. ApplicationFunction "Signature Creation" (inside E15)
E21. ApplicationFunction "Document Packaging" (inside E16)
E22. ApplicationComponent "SMP" (inside E14)
E23. ApplicationComponent "BDXL" (inside E14)
E24. ApplicationComponent "Access Point" (inside E14)
E25. ApplicationComponent "eSignature" (inside E15)
E26. DataObject "Document Container" (inside E16)

Relationships:
R1. Assignment from E1 to E2
R2. Access with accessType=Write from E21 to E26
R3. Serving from E18 to E12
R4. Serving from E17 to E12
R5. Serving from E19 to E13
R6. Assignment from E22 to E17
R7. Assignment from E24 to E19
R8. Assignment from E23 to E18
R9. Serving from E20 to E13
R10. Assignment from E25 to E20
R11. Serving from E13 to E7
R12. Aggregation from E13 to E21
R13. Serving from E12 to E7
R14. Serving from E11 to E5
R15. Serving from E10 to E4
