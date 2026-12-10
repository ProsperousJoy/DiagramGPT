Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 11 elements and 6 relationships.
Title: ContextMap

Elements:
E1. Grouping "Telegram BC"
E2. Grouping "Identity BC"
E3. Grouping "Project Management BC"
E4. Grouping "Voting BC"
E5. Grouping "Grade BC"
E6. Container "LEGEND"
E7. Label (no label) (inside E6)
E8. Label "Bounded Context" (inside E6)
E9. Label (no label) (inside E6)
E10. Label (no label) (inside E6)
E11. Label "In this Context Map, relations can be: - Conformist: 2 teams in an upstream/downstream relationship. Upstream has no motivation to provide specific or new features for the downstream team. Downstream team doesn't put effort in translation. - Customer/Supplier: 2 teams in an upstream/downstream relationship. Upstream can succeed interdependently of the downstream team. Downstream priorities factor into upstream planning." (inside E6)

Relationships:
R1. Serving from E2 to E5 "Published Language"
R2. Serving from E2 to E4 "Published Language"
R3. Serving from E2 to E3 "Published Language"
R4. Serving from E5 to E4 "Conformist"
R5. Line from E9 to E10
R6. Assignment from E1 to E2 "Anti-Corruption Layer"
