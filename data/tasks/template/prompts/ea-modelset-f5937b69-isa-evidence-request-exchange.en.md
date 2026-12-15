Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 16 elements and 12 relationships.
Title: isa-evidence-request-exchange

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Data Provider"
E3. BusinessFunction "Evidence Retrieval"
E4. BusinessService "Evidence Request Processing"
E5. BusinessFunction "Evidence Requesting" (inside E3)
E6. BusinessInteraction "Evidence Request Exchange"
E7. ApplicationComponent "TOOP Connector"
E8. ApplicationFunction "Routing Metadata Discovery" (inside E7)
E9. ApplicationFunction "Evidence Exchange" (inside E7)
E10. ApplicationComponent "eDelivery"
E11. ApplicationFunction "Capability Lookup" (inside E10)
E12. ApplicationFunction "Dynamic Service Location" (inside E10)
E13. ApplicationFunction "Message Exchange" (inside E10)
E14. ApplicationComponent "SMP" (inside E10)
E15. ApplicationComponent "BDXL" (inside E10)
E16. ApplicationComponent "Access Point" (inside E10)

Relationships:
R1. Composition from E5 to E6
R2. Serving from E9 to E6
R3. Serving from E8 to E6
R4. Serving from E13 to E9
R5. Assignment from E16 to E13
R6. Assignment from E15 to E12
R7. Serving from E11 to E8
R8. Serving from E12 to E8
R9. Assignment from E14 to E11
R10. Serving from E4 to E6
R11. Assignment from E1 to E3
R12. Assignment from E2 to E4
