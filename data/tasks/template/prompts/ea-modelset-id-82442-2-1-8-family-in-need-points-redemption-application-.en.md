Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 24 elements and 37 relationships.
Title: 2.1.8. Family in need points redemption - Application Coverage

Elements:
E1. BusinessActor "Family in need"
E2. BusinessActor "Retail"
E3. BusinessProcess "Family in need points redemption"
E4. BusinessEvent "Redemption ignored" (inside E3)
E5. BusinessProcess "Nearby retail detection" (inside E3)
E6. BusinessEvent "Nearby retail detected" (inside E3)
E7. BusinessEvent "Redemption decided" (inside E3)
E8. OrJunction "OR" (inside E3)
E9. OrJunction "OR" (inside E3)
E10. BusinessEvent "Points balance updated" (inside E3)
E11. BusinessProcess "Retail Storefront interaction" (inside E3)
E12. BusinessProcess "Retail location & selection" (inside E3)
E13. BusinessProcess "Points redemption (Retail TX)" (inside E3)
E14. OrJunction "OR" (inside E3)
E15. OrJunction "OR" (inside E3)
E16. BusinessEvent "Redemption delayed" (inside E3)
E17. ApplicationComponent "HeyBlue Business Rules"
E18. ApplicationComponent "HeyBlue Tracking & Notification"
E19. ApplicationComponent "HeyBlue Store Service"
E20. ApplicationComponent "HeyBlue Catalog Service"
E21. ApplicationComponent "HeyBlue Mobile"
E22. ApplicationComponent "HeyBlue Web"
E23. ApplicationComponent "HeyBlue Scoring"
E24. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Relationships:
R1. Serving from E21 to E13
R2. Serving from E21 to E11
R3. Serving from E21 to E12
R4. Serving from E22 to E13
R5. Serving from E22 to E11
R6. Serving from E22 to E12
R7. Serving from E2 to E13
R8. Flow from E10 to E14
R9. Triggering from E1 to E16
R10. Serving from E1 to E13
R11. Triggering from E1 to E12
R12. Triggering from E1 to E7
R13. Triggering from E1 to E4
R14. Flow from E4 to E10 "state not changed"
R15. Flow from E14 to E11
R16. Flow from E14 to E5
R17. Triggering from E10 to E1 "notification"
R18. Triggering from E13 to E10
R19. Flow from E9 to E4
R20. Flow from E9 to E7
R21. Triggering from E5 to E6
R22. Flow from E16 to E10 "state not changed"
R23. Flow from E6 to E8
R24. Triggering from E6 to E1 "notification"
R25. Flow from E11 to E15
R26. Flow from E15 to E16
R27. Flow from E15 to E7
R28. Flow from E8 to E9
R29. Flow from E8 to E11
R30. Flow from E12 to E13
R31. Flow from E7 to E13
R32. Flow from E7 to E12
R33. Serving from E20 to E11
R34. Serving from E17 to E5
R35. Serving from E18 to E5
R36. Serving from E19 to E11
R37. Serving from E23 to E13
