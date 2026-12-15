Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 12 relationships.
Title: 07 Value Stream - Design Pattern

Elements:
E1. Label "Value Stream - Design Pattern"
E2. Value "Value 1"
E3. Value "Value 2"
E4. Value "Value 3"
E5. Stakeholder "Stakeholder"
E6. ValueStream "Value Stream"
E7. ValueStream "Value Stage 1" (inside E6)
E8. ValueStream "Value Stage 2" (inside E6)
E9. ValueStream "Value Stage 3" (inside E6)
E10. Requirement "Demand (Requirement)"
E11. Outcome "Outcome"
E12. Capability "Capability Area 1"
E13. Capability "Capability Area 2"
E14. Capability "Capability Area 3"
E15. Capability "Capability 1.1" (inside E12)
E16. Capability "Capability 2.1" (inside E13)
E17. Capability "Capability 3.1" (inside E14)
E18. Capability "Capability 1.2" (inside E12)
E19. Capability "Capability 2.2" (inside E13)
E20. Capability "Capability 3.2" (inside E14)
E21. Label "Updated at 2021/04/12"

Relationships:
R1. Flow from E7 to E8
R2. Flow from E8 to E9
R3. Influence from E9 to E11
R4. Association with isDirected=true from E10 to E6
R5. Association from E2 to R1
R6. Association from E3 to R2
R7. Association from E4 to R3
R8. Association from E4 to E5
R9. Association from E5 to E11
R10. Serving from E12 to E7
R11. Serving from E13 to E8
R12. Serving from E14 to E9
