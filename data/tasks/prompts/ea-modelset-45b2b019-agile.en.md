Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 13 relationships.
Title: agile

Elements:
E1. BusinessProcess "Epic Backlog"
E2. BusinessProcess "Sprint Scoping"
E3. BusinessProcess "Iterative Data Architecture"
E4. BusinessProcess "Data Modelling"
E5. Label "A short term fine grain function with a fast cadence"
E6. Label "A long term coarse grain function with a slower cadence"
E7. BusinessFunction "Enhance Logical Model"
E8. BusinessFunction "Generate Physical Models"
E9. BusinessFunction "Enrich/harvest Conceptual Model"
E10. BusinessRole "Data Modeller"
E11. BusinessRole "Data Architect"

Relationships:
R1. Assignment from E11 to E9 "assigned to"
R2. Serving from E1 to E3
R3. Association from E3 to E9
R4. Triggering from E3 to E3 "Slower cadence"
R5. Triggering from E2 to E4
R6. Triggering from E4 to E4 "Faster Cadence"
R7. Association from E4 to E7
R8. Assignment from E10 to E7 "assigned to"
R9. Assignment from E10 to E8 "assigned to"
R10. Line from E6 to E9
R11. Line from E7 to E5
R12. Triggering from E7 to E8
R13. Line from E8 to E5
