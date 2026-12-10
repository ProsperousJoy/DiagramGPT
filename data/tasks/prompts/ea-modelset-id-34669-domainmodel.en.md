Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 6 relationships.
Title: DomainModel

Elements:
E1. Grouping "Identity BC"
E2. BusinessObject "Tenant" (inside E1)
E3. BusinessObject "User" (inside E1)
E4. BusinessObject "Member" (inside E1)
E5. BusinessObject "Group" (inside E1)
E6. BusinessObject "Role" (inside E1)
E7. Container "LEGEND"
E8. Label (no label) (inside E7)
E9. Label "Aggregates from this Application/Bounded Context" (inside E7)
E10. Label (no label) (inside E7)
E11. Label "Aggregates from other Application/Bounded Context" (inside E7)

Relationships:
R1. Association from E6 to E2
R2. Aggregation from E4 to E6
R3. Aggregation from E4 to E3
R4. Aggregation from E4 to E5
R5. Association from E4 to E2
R6. Composition from E2 to E5
