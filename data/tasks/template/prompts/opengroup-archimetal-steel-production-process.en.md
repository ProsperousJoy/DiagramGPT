Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: Steel production process

Elements:
E1. BusinessFunction "Production"
E2. BusinessActor "Production center"
E3. BusinessFunction "Logistics"
E4. Grouping "Logistics processes"
E5. Grouping "Physical production processes"
E6. TechnologyProcess "Processing raw materials" (inside E5)
E7. TechnologyProcess "Steel making" (inside E5)
E8. TechnologyProcess "Casting" (inside E5)
E9. TechnologyProcess "Rolling" (inside E5)
E10. TechnologyProcess "Storage" (inside E4)
E11. TechnologyProcess "Transportation" (inside E4)

Relationships:
R1. Realization from E5 to E1
R2. Triggering from E8 to E9
R3. Triggering from E6 to E7
R4. Triggering from E9 to E10
R5. Triggering from E7 to E8
R6. Assignment from E2 to E1
R7. Assignment from E2 to E3
R8. Realization from E4 to E3
R9. Triggering from E10 to E11
