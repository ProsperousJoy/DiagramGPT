Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 3 elements and 2 relationships.
Title: bc-user-authentication

Elements:
E1. BusinessInteraction "Identity Exchange"
E2. BusinessObject "User Identity"
E3. BusinessFunction "User Authentication"

Relationships:
R1. Access with accessType=Write from E3 to E2
R2. Access with accessType=Write from E1 to E2
