Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 20 elements and 11 relationships.
Title: ESDC-EA-SAS On Boarding

Elements:
E1. Label "ESDC Enterprise Architecture Solution Architecture Services On Boarding Hierarchy Diagram"
E2. Label "All On Boarding processes for SAS Member to on board"
E3. Label "v0.1.2022-05-12"
E4. BusinessObject "ESDC Pre-Arrival Checklist"
E5. BusinessEvent "ESDC Worker Arrival (Day One)"
E6. BusinessProcess "ESDC On Boarding"
E7. BusinessObject "EA Pre-Arrival Checklist"
E8. BusinessProcess "Enterprise Architect On Boarding"
E9. BusinessObject "SAS Pre-Arrival Checklist"
E10. BusinessProcess "Solution Architecture Services On Boarding"
E11. Grouping "SAS Team On Boarding Information"
E12. Resource "New Worker Info"
E13. Resource "On-Site Work Information" (inside E11)
E14. Resource "Architecture Artifacts" (inside E11)
E15. Resource "New ESDC Worker Info" (inside E12)
E16. Resource "New EA Worker Info" (inside E15)
E17. Resource "Team Information" (inside E11)
E18. Resource "SAS Knowledge Base" (inside E11)
E19. Resource "New SAS Worker Info" (inside E16)
E20. Resource "SAS Services" (inside E11)

Relationships:
R1. Specialization from E6 to E8
R2. Association from E4 to E5
R3. Specialization from E8 to E10
R4. Association from E7 to E5
R5. Association from E9 to E5
R6. Flow from E5 to E6
R7. Flow from E5 to E8
R8. Flow from E5 to E10
R9. Aggregation from E12 to E16
R10. Aggregation from E12 to E19
R11. Association from E19 to E11
