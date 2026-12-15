Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 7 relationships.
Title: bc-user-mgt

Elements:
E1. BusinessFunction "User Management"
E2. BusinessFunction "User Identification" (inside E1)
E3. BusinessFunction "Consent Collection" (inside E1)
E4. BusinessFunction "User Approval" (inside E1)
E5. BusinessObject "User Identity"
E6. BusinessObject "User Explicit Request"
E7. BusinessObject "Evidence"
E8. BusinessObject "User Approval"
E9. BusinessInteraction "Identity Exchange"

Relationships:
R1. Access with accessType=Write from E2 to E5
R2. Composition from E2 to E9
R3. Access with accessType=Write from E3 to E6
R4. Access with accessType=Read from E3 to E7
R5. Access with accessType=Write from E4 to E8
R6. Access with accessType=Read from E4 to E7
R7. Access with accessType=Write from E9 to E5
