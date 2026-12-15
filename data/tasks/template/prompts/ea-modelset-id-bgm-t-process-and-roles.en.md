Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 7 elements and 5 relationships.
Title: Process and Roles

Elements:
E1. BusinessRole "Role 2"
E2. BusinessService "Service"
E3. BusinessProcess "BProcess"
E4. BusinessObject "Object"
E5. BusinessRole "Role"
E6. BusinessProcess "Process 1" (inside E3)
E7. BusinessProcess "Process 2" (inside E3)

Relationships:
R1. Triggering from E6 to E7
R2. Realization from E3 to E2
R3. Serving from E2 to E1
R4. Assignment from E5 to E3
R5. Access with accessType=ReadWrite from E3 to E4
