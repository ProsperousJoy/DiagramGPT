Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 9 relationships.
Title: 02 Production and Logistics of ArchiMetal

Elements:
E1. BusinessFunction "Production"
E2. BusinessActor "Production Center"
E3. BusinessFunction "Logistics"
E4. Grouping "Physical Production Processes"
E5. Grouping "Logistics Processes"
E6. TechnologyProcess "Processing Raw Materials" (inside E4)
E7. TechnologyProcess "Steel Making" (inside E4)
E8. TechnologyProcess "Casting" (inside E4)
E9. TechnologyProcess "Rolling" (inside E4)
E10. TechnologyProcess "Storage" (inside E5)
E11. TechnologyProcess "Transportation" (inside E5)

Relationships:
R1. Assignment from E2 to E1
R2. Assignment from E2 to E3
R3. Realization from E5 to E3
R4. Triggering from E10 to E11
R5. Realization from E4 to E1
R6. Triggering from E6 to E7
R7. Triggering from E7 to E8
R8. Triggering from E8 to E9
R9. Triggering from E9 to E10
