Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 18 elements and 12 relationships.
Title: ESDC EARB EA Assessment (CURRENT)

Elements:
E1. Label "CURRENT STATE Common Process"
E2. BusinessService "[ESDC-EA] Provide EA Assessment <<ESDC EARB>>"
E3. BusinessInteraction "Facilitated EA Assessment Review & Meeting" (inside E2)
E4. BusinessEvent "EA Requests EA Assessment"
E5. OrJunction "Junction" (inside E2)
E6. Representation "EA Assessment <<EARB Deck Slide(s)>>"
E7. BusinessInteraction "EARB Deck Reviews (N Times)" (inside E2)
E8. BusinessProcess "Pre-Brief Review of EA Assessment" (inside E2)
E9. BusinessProcess "Finalize EA Assessment" (inside E2)
E10. BusinessProcess "Draft EA Assessment" (inside E2)
E11. Principle "ESDC EA Assessment Criteria"
E12. BusinessCollaboration "EARB EA Assessment Group"
E13. BusinessCollaboration "EARB Co-Chairs"
E14. Assessment "ESDC EA Assessment"
E15. Goal "Technical Fit For Business Needs" (inside E11)
E16. BusinessRole "Lead Enterprise Architect" (inside E12)
E17. BusinessCollaboration "EARB Deck Review Attendees" (inside E12)
E18. BusinessRole "ESDC CIO" (inside E13)

Relationships:
R1. Triggering from E4 to E5
R2. Influence from E2 to E14
R3. Triggering from E3 to E10
R4. Triggering from E10 to E7
R5. Triggering from E5 to E3
R6. Triggering from E5 to E10
R7. Triggering from E8 to E9
R8. Access with accessType=Write from E9 to E6
R9. Triggering from E7 to E8
R10. Association from E11 to E10
R11. Assignment from E13 to E8
R12. Assignment from E16 to E10
