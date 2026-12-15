Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 3 elements and 2 relationships.
Title: ba-participant-lookup

Elements:
E1. BusinessObject "CA Info Request"
E2. BusinessObject "CA Information"
E3. BusinessFunction "Competent Authority Lookup"

Relationships:
R1. Access with accessType=Write from E3 to E2
R2. Access with accessType=Read from E3 to E1
