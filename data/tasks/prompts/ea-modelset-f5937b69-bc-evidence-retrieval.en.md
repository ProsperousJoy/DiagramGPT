Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 8 relationships.
Title: bc-evidence-retrieval

Elements:
E1. BusinessFunction "Evidence Retrieval"
E2. BusinessFunction "Evidence Provider Discovery" (inside E1)
E3. BusinessFunction "Evidence Requesting" (inside E1)
E4. BusinessObject "Evidence Type"
E5. BusinessObject "CA Information"
E6. BusinessObject "Evidence Request"
E7. BusinessInteraction "Competent Authority Information Exchange"
E8. BusinessInteraction "Evidence Request Exchange"

Relationships:
R1. Access with accessType=Read from E3 to E5
R2. Composition from E3 to E8
R3. Access with accessType=Write from E3 to E6
R4. Access with accessType=Read from E2 to E4
R5. Access with accessType=Write from E2 to E5
R6. Composition from E2 to E7
R7. Access with accessType=ReadWrite from E8 to E6
R8. Access with accessType=ReadWrite from E7 to E5
