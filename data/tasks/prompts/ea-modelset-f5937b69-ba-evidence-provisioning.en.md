Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 7 relationships.
Title: ba-evidence-provisioning

Elements:
E1. BusinessInteraction "Evidence Exchange"
E2. BusinessObject "User Explicit Request"
E3. BusinessObject "User Identity"
E4. BusinessObject "Evidence"
E5. BusinessFunction "Evidence Provisioning"
E6. BusinessFunction "Legal Control" (inside E5)
E7. BusinessFunction "User Authorization" (inside E5)
E8. BusinessFunction "Evidence Extraction" (inside E5)
E9. BusinessFunction "Evidence Transmission" (inside E5)

Relationships:
R1. Access with accessType=Read from E7 to E3
R2. Access with accessType=Write from E8 to E4
R3. Access with accessType=Read from E8 to E3
R4. Access with accessType=Read from E6 to E2
R5. Access with accessType=Read from E9 to E4
R6. Composition from E9 to E1
R7. Access with accessType=ReadWrite from E1 to E4
