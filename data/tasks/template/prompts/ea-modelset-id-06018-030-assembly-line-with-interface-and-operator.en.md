Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 8 elements and 8 relationships.
Title: 030 Assembly Line with Interface and Operator

Elements:
E1. Facility "Factory"
E2. BusinessRole "Operator"
E3. Equipment "Assembly Line"
E4. TechnologyInterface "Control Panel"
E5. Material "Computer Module"
E6. TechnologyProcess "Assemble Dalek"
E7. Material "Dalek"
E8. Material "Body"

Relationships:
R1. Assignment from E1 to E2
R2. Assignment from E1 to E3
R3. Composition from E3 to E4
R4. Assignment from E3 to E6
R5. Serving from E4 to E2
R6. Access with accessType=ReadWrite from E6 to E5
R7. Access with accessType=ReadWrite from E6 to E8
R8. Access with accessType=Write from E6 to E7
