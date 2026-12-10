Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 15 relationships.
Title: EA-SAS Lite Project Assessment

Elements:
E1. BusinessService "[SAS] Provide EA Feedback <<Lite Projects>>"
E2. BusinessInteraction "BRM Facilitated Stakeholder Meeting" (inside E1)
E3. BusinessEvent "EA Requests SAS Feedback"
E4. OrJunction "Junction" (inside E1)
E5. BusinessObject "SAS Lite Project EA Assessment"
E6. BusinessProcess "Draft EA Assessment" (inside E1)
E7. BusinessInteraction "SAS Peer Review" (inside E1)
E8. BusinessProcess "Finalize EA Assessment" (inside E1)
E9. Principle "GC EA Principles"
E10. Principle "ESDC EA Principles"
E11. BusinessCollaboration "SAS Peer Review Team"
E12. Assessment "SAS Lite Assessment"
E13. BusinessRole "Assigned Enterprise Architect" (inside E11)
E14. BusinessRole "Peer Enterprise Architect" (inside E11)
E15. Goal "Reduce Technical Debt"

Relationships:
R1. Triggering from E3 to E4
R2. Association from E9 to E6
R3. Association from E10 to E6
R4. Influence from E1 to E12
R5. Triggering from E2 to E6
R6. Triggering from E7 to E8
R7. Triggering from E4 to E2
R8. Triggering from E4 to E6
R9. Triggering from E6 to E7
R10. Realization from E6 to E15
R11. Access with accessType=Write from E8 to E5
R12. Assignment from E11 to E7
R13. Assignment from E13 to E8
R14. Assignment from E13 to E6
R15. Assignment from E13 to E2
