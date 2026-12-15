Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 12 elements and 5 relationships.
Title: 09 Relation of the Value Stream and Business Process

Elements:
E1. Label "Relation of the Value Stream and Business Process"
E2. ValueStream "Value Stream"
E3. ValueStream "Value Stage 1" (inside E2)
E4. ValueStream "Value Stage 2" (inside E2)
E5. ValueStream "Value Stage 3" (inside E2)
E6. Label "Business Model"
E7. BusinessProcess "Business Process 1"
E8. Label "Operating Model"
E9. BusinessProcess "Business Process Step 1" (inside E7)
E10. BusinessProcess "Business Process Step 2" (inside E7)
E11. BusinessProcess "Business Process Step 3" (inside E7)
E12. Label "Updated at 2021/04/12"

Relationships:
R1. Flow from E3 to E4
R2. Flow from E4 to E5
R3. Realization from E7 to E2
R4. Triggering from E10 to E11
R5. Triggering from E9 to E10
