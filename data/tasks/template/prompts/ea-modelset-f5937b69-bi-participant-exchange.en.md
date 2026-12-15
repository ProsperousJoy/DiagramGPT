Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 6 relationships.
Title: bi-participant-exchange

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessObject "CA Info Request"
E3. BusinessRole "Evidence Service Broker"
E4. BusinessFunction "Evidence Retrieval" (inside E1)
E5. BusinessInteraction "Competent Authority Information Exchange"
E6. BusinessFunction "Evidence Provider Discovery" (inside E4)
E7. BusinessFunction "Competent Authority Lookup" (inside E3)
E8. BusinessObject "CA Information"
E9. BusinessService "Competent Authority Lookup Service"

Relationships:
R1. Composition from E6 to E5
R2. Assignment from E3 to E9
R3. Realization from E7 to E9
R4. Access with accessType=ReadWrite from E5 to E8
R5. Access with accessType=ReadWrite from E5 to E2
R6. Serving from E9 to E5
