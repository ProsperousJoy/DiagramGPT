Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 15 elements and 23 relationships.
Title: 2.1.2. Charity points redemption - Application Coverage

Elements:
E1. BusinessActor "Charity"
E2. BusinessActor "Retail"
E3. BusinessProcess "Charity points redemption"
E4. BusinessEvent "Redemption decided" (inside E3)
E5. BusinessProcess "Retail location & selection" (inside E3)
E6. BusinessProcess "Points redemption (Retail TX)" (inside E3)
E7. BusinessEvent "Points balance updated"
E8. BusinessProcess "Retail Storefront interaction" (inside E3)
E9. OrJunction "OR" (inside E3)
E10. BusinessEvent "Redemption delayed" (inside E3)
E11. ApplicationComponent "HeyBlue Catalog Service"
E12. ApplicationComponent "HeyBlue Mobile"
E13. ApplicationComponent "HeyBlue Web"
E14. ApplicationComponent "HeyBlue Scoring"
E15. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Relationships:
R1. Serving from E12 to E6
R2. Serving from E12 to E5
R3. Serving from E12 to E8
R4. Serving from E13 to E6
R5. Serving from E13 to E5
R6. Serving from E13 to E8
R7. Serving from E2 to E6
R8. Flow from E7 to E8
R9. Triggering from E1 to E10
R10. Triggering from E1 to E4
R11. Serving from E1 to E5
R12. Serving from E1 to E6
R13. Serving from E1 to E8
R14. Triggering from E6 to E7
R15. Flow from E5 to E6
R16. Flow from E9 to E10
R17. Flow from E9 to E4
R18. Flow from E10 to E7 "state not changed"
R19. Flow from E4 to E5
R20. Flow from E8 to E9
R21. Triggering from E7 to E1 "notification"
R22. Serving from E11 to E8
R23. Serving from E14 to E6
