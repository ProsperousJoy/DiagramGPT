Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 13 elements and 20 relationships.
Title: 2.1.13. Storefront management - Application Coverage

Elements:
E1. BusinessActor "Municipality"
E2. BusinessActor "Charity"
E3. BusinessActor "Retail"
E4. BusinessProcess "Storefront management"
E5. BusinessEvent "Ready for storefront creation"
E6. BusinessProcess "Content submission & management" (inside E4)
E7. BusinessEvent "Storefront created"
E8. OrJunction "OR" (inside E4)
E9. BusinessProcess "Catalog management" (inside E4)
E10. ApplicationComponent "HeyBlue Store Service"
E11. ApplicationComponent "HeyBlue Web"
E12. ApplicationComponent "HeyBlue Catalog Service"
E13. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Relationships:
R1. Serving from E2 to E6
R2. Triggering from E2 to E7
R3. Serving from E3 to E6
R4. Serving from E3 to E9
R5. Triggering from E3 to E7
R6. Serving from E11 to E6
R7. Serving from E11 to E9
R8. Triggering from E7 to E3 "notification"
R9. Triggering from E7 to E2 "notification"
R10. Triggering from E7 to E1 "notification"
R11. Flow from E5 to E6
R12. Flow from E9 to E6
R13. Flow from E9 to E7
R14. Flow from E6 to E8
R15. Flow from E8 to E9 "retail & municipality only"
R16. Flow from E8 to E7
R17. Serving from E12 to E9
R18. Serving from E1 to E6
R19. Triggering from E1 to E7
R20. Serving from E10 to E6
