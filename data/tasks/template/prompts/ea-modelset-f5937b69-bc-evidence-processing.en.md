Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 3 elements and 2 relationships.
Title: bc-evidence-processing

Elements:
E1. BusinessFunction "Evidence Processing"
E2. BusinessObject "User Approval"
E3. BusinessObject "Evidence"

Relationships:
R1. Access with accessType=Read from E1 to E3
R2. Access with accessType=Read from E1 to E2
