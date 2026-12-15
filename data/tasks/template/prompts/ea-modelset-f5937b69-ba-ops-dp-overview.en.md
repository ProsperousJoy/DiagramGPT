Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 9 relationships.
Title: ba-ops-dp-overview

Elements:
E1. BusinessProcess "Provide Evidence"
E2. BusinessProcess "Check Legitimacy of Evidence Request" (inside E1)
E3. BusinessProcess "Authorize User to Access Evidence" (inside E1)
E4. BusinessProcess "Extract Data for User" (inside E1)
E5. BusinessProcess "Issue Evidence to Requesting CA" (inside E1)
E6. BusinessRole "Data Provider"
E7. BusinessFunction "Evidence Provisioning" (inside E6)
E8. BusinessFunction "Legal Control" (inside E7)
E9. BusinessFunction "User Authorization" (inside E7)
E10. BusinessFunction "Evidence Extraction" (inside E7)
E11. BusinessFunction "Evidence Transmission" (inside E7)
E12. BusinessInteraction "Evidence Exchange"

Relationships:
R1. Flow from E2 to E3
R2. Flow from E4 to E5
R3. Flow from E3 to E4
R4. Assignment from E6 to E1
R5. Serving from E10 to E4
R6. Serving from E11 to E5
R7. Composition from E11 to E12
R8. Serving from E9 to E3
R9. Serving from E8 to E2
