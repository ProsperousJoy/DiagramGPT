Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 12 relationships.
Title: Ketensamenwerking

Elements:
E1. BusinessRole "Verantwoordelijke organisatie 1"
E2. BusinessRole "Verantwoordelijke organisatie 2"
E3. BusinessProcess "Bedrijfsproces 1"
E4. BusinessInteraction "Ketensamenwerking"
E5. BusinessProcess "Bedrijfsproces 2"
E6. BusinessProcess "Deelproces 1B"
E7. BusinessProcess "Deelproces 1C"
E8. BusinessProcess "Deelproces 1A"
E9. BusinessRole "Uitvoerende organisatie 1"
E10. BusinessRole "Uitvoerende organisatie 2"

Relationships:
R1. Serving from E3 to E4
R2. Serving from E5 to E4
R3. Assignment from E1 to E3
R4. Assignment from E2 to E5
R5. Aggregation from E3 to E8
R6. Aggregation from E3 to E6
R7. Aggregation from E3 to E7
R8. Assignment from E9 to E3
R9. Assignment from E10 to E5
R10. Assignment from E9 to E8
R11. Assignment from E9 to E6
R12. Assignment from E10 to E7
