Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 9 elements and 6 relationships.
Title: bi-identity-exchange

Elements:
E1. BusinessRole "Data Consumer"
E2. BusinessObject "Authentication Request"
E3. BusinessObject "User Identity"
E4. BusinessRole "Identity Provider"
E5. BusinessFunction "User Management" (inside E1)
E6. BusinessFunction "User Authentication" (inside E4)
E7. BusinessInteraction "Identity Exchange"
E8. BusinessFunction "User Identification" (inside E5)
E9. BusinessService "User Authentication Service"

Relationships:
R1. Composition from E8 to E7
R2. Assignment from E4 to E9
R3. Realization from E6 to E9
R4. Access with accessType=Write from E7 to E3
R5. Access with accessType=Read from E7 to E2
R6. Serving from E9 to E7
