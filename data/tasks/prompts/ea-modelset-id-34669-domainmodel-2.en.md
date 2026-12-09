Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 16 relationships.
Title: DomainModel

Elements:
E1. Grouping "Grade BC"
E2. BusinessObject "Tenant"
E3. BusinessObject "Competence" (inside E1)
E4. BusinessObject "Artifact" (inside E1)
E5. BusinessObject "Specialist" (inside E1)
E6. BusinessObject "Member"
E7. BusinessObject "Endorsement" (inside E1)
E8. BusinessObject "Assignment" (inside E1)
E9. BusinessObject "Recognizer" (inside E1)
E10. Container "LEGEND"
E11. Label (no label) (inside E10)
E12. Label "Aggregates from this Application/Bounded Context" (inside E10)
E13. Label (no label) (inside E10)
E14. Label "Aggregates from other Application/Bounded Context" (inside E10)

Relationships:
R1. Aggregation from E4 to E5 "authors (has many)"
R2. Aggregation from E4 to E5 "creartedBy (has one)"
R3. Association from E4 to E2
R4. Aggregation from E7 to E4 "has one"
R5. Aggregation from E7 to E9 "recognizer (has one)"
R6. Association from E7 to E2
R7. Composition from E5 to E8 "has many"
R8. Composition from E5 to E7 "received_endorsements (has many)"
R9. Association from E5 to E6
R10. Association from E5 to E2
R11. Association from E8 to E2
R12. Aggregation from E3 to E4
R13. Aggregation from E3 to E5 "owner (has one)"
R14. Association from E3 to E2
R15. Association from E9 to E6
R16. Association from E9 to E2
