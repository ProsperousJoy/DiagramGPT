Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 14 relationships.
Title: ESDC Conceptual Security Model

Elements:
E1. BusinessRole "Threat Agent"
E2. BusinessEvent "Threat Event"
E3. BusinessEvent "Loss Event"
E4. Assessment "Risk"
E5. Goal "Control Objective"
E6. Assessment "Vunerability"
E7. Requirement "Security Requirement"
E8. Principle "Security Principle"
E9. Resource "Asset at Risk"
E10. Requirement "Control Measure"
E11. Grouping "Implemented Control Measures"
E12. BusinessService "Implemented Control Measure" (inside E11)
E13. ApplicationService "Implemented Control Measure" (inside E11)
E14. TechnologyService "Implemented Control Measures" (inside E11)

Relationships:
R1. Association from E2 to E6
R2. Triggering from E2 to E3
R3. Association from E3 to E6
R4. Influence from E3 to E4
R5. Association from E9 to E11
R6. Association from E6 to E9
R7. Association from E5 to E4
R8. Realization from E7 to E5
R9. Specialization from E10 to E7
R10. Realization from E10 to E8
R11. Realization from E11 to E10
R12. Influence from E11 to E6
R13. Triggering from E1 to E2
R14. Realization from E8 to E5
