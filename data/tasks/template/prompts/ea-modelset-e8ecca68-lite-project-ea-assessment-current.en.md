Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 22 relationships.
Title: Lite Project EA Assessment (CURRENT)

Elements:
E1. Label "ESDC Lite Project EA Assessment Process"
E2. Label "DRAFT"
E3. Label "Diagram Audience: EA Team (SAS, IA, AER) Diagram Purpose: For discussion purposes only (e.g. HOW EARB should be lead by SA)"
E4. Label "v0.1.20230127"
E5. BusinessService "[SAS] Provide EA Feedback <<Lite Projects>>"
E6. BusinessInteraction "BRM Facilitated Stakeholder Meeting" (inside E5)
E7. BusinessRole "Lite Project Team" (inside E5)
E8. BusinessEvent "Lite Project Proposed"
E9. BusinessEvent "EA Requests SAS Feedback"
E10. OrJunction "Junction" (inside E5)
E11. BusinessObject "SAS Lite Project EA Assessment"
E12. BusinessProcess "Create Teams Chat Group" (inside E5)
E13. BusinessProcess "Draft EA Assessment" (inside E5)
E14. BusinessInteraction "SAS Peer Review" (inside E5)
E15. BusinessProcess "Finalize EA Assessment" (inside E5)
E16. SystemSoftware "PMIS (Project Management Info System)"
E17. SystemSoftware "Azure DevOps"
E18. BusinessCollaboration "SAS Peer Review Team"
E19. BusinessRole "Assigned Enterprise Architect" (inside E18)
E20. BusinessRole "Peer Enterprise Architect" (inside E18)
E21. Principle "GC EA Principles"
E22. Principle "ESDC EA Principles"
E23. Assessment "SAS Lite Assessment"
E24. Goal "Reduce Technical Debt"

Relationships:
R1. Triggering from E9 to E10
R2. Association from E21 to E13
R3. Association from E22 to E13
R4. Influence from E5 to E23
R5. Triggering from E6 to E13
R6. Triggering from E14 to E15
R7. Triggering from E10 to E6
R8. Triggering from E10 to E12
R9. Triggering from E13 to E14
R10. Realization from E13 to E24
R11. Access with accessType=Write from E15 to E11
R12. Assignment from E7 to E6
R13. Triggering from E12 to E13
R14. Association from E12 to E7
R15. Association from E12 to E18
R16. Assignment from E18 to E14
R17. Assignment from E18 to E15
R18. Assignment from E18 to E6
R19. Assignment from E19 to E13
R20. Triggering from E8 to E9
R21. Serving from E17 to E9
R22. Flow from E16 to E8
