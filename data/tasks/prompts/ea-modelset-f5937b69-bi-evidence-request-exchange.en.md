Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 5 relationships.
Title: bi-evidence-request-exchange

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessObject "Evidence Request"
E3. BusinessRole "Data Provider"
E4. BusinessFunction "Evidence Retrieval" (inside E1)
E5. BusinessFunction "Evidence Provisioning" (inside E3)
E6. BusinessFunction "Evidence Requesting" (inside E4)
E7. BusinessInteraction "Evidence Request Exchange"
E8. BusinessService "Evidence Request Processing"

Relationships:
R1. Access with accessType=ReadWrite from E7 to E2
R2. Composition from E6 to E7
R3. Assignment from E3 to E8
R4. Realization from E5 to E8
R5. Serving from E8 to E7
