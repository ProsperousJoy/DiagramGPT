Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 3 elements and 3 relationships.
Title: bc-provision-publication

Elements:
E1. BusinessInteraction "Service Offering Exchange"
E2. BusinessObject "Service Offering"
E3. BusinessFunction "Service Offering Publication"

Relationships:
R1. Access with accessType=Write from E3 to E2
R2. Composition from E3 to E1
R3. Access with accessType=ReadWrite from E1 to E2
