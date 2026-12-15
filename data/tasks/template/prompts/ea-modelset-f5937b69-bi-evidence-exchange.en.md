Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 5 relationships.
Title: bi-evidence-exchange

Elements:
E1. BusinessRole "Data Provider"
E2. BusinessObject "Evidence"
E3. BusinessRole "Data Consumer"
E4. BusinessFunction "Evidence Provisioning" (inside E1)
E5. BusinessFunction "Evidence Transmission" (inside E4)
E6. BusinessInteraction "Evidence Exchange"
E7. BusinessFunction "Evidence Processing" (inside E3)
E8. BusinessService "Evidence Processing"

Relationships:
R1. Composition from E5 to E6
R2. Access with accessType=ReadWrite from E6 to E2
R3. Assignment from E3 to E8
R4. Realization from E7 to E8
R5. Serving from E8 to E6
