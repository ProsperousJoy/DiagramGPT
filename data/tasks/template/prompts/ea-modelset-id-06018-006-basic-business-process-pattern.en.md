Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 6 elements and 6 relationships.
Title: 006 Basic Business Process Pattern

Elements:
E1. BusinessService "Business Service"
E2. BusinessInterface "Business Interface"
E3. BusinessObject "Business Object"
E4. BusinessProcess "Business Process"
E5. BusinessRole "Business Role"
E6. BusinessActor "Business Actor"

Relationships:
R1. Assignment from E2 to E1
R2. Realization from E4 to E1
R3. Access with accessType=Write from E4 to E3
R4. Assignment from E5 to E4 "perform"
R5. Composition from E5 to E2
R6. Assignment from E6 to E5
