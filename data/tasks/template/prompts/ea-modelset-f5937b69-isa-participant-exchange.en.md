Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 11 relationships.
Title: isa-participant-exchange

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessRole "Evidence Service Broker"
E3. BusinessFunction "Evidence Retrieval"
E4. BusinessInteraction "Competent Authority Information Exchange"
E5. BusinessFunction "Evidence Provider Discovery" (inside E3)
E6. BusinessService "Competent Authority Lookup Service"
E7. ApplicationComponent "TOOP Connector"
E8. ApplicationComponent "PePPOL Directory"
E9. ApplicationFunction "Data Provider Discovery" (inside E7)
E10. ApplicationFunction "Participant Lookup" (inside E8)
E11. ApplicationService "Data Provider Lookup Service"
E12. ApplicationComponent "Participant Directory" (inside E8)
E13. ApplicationInterface "Data Provider Lookup Interface"

Relationships:
R1. Assignment from E12 to E10
R2. Composition from E12 to E13
R3. Realization from E10 to E11
R4. Assignment from E1 to E3
R5. Assignment from E2 to E6
R6. Serving from E9 to E5
R7. Composition from E5 to E4
R8. Serving from E6 to E4
R9. Serving from E11 to E9
R10. Realization from E11 to E6
R11. Assignment from E13 to E11
