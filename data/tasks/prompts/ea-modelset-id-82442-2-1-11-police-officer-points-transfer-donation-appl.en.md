Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 22 elements and 40 relationships.
Title: 2.1.11. Police Officer points transfer / donation - Application Coverage

Elements:
E1. BusinessActor "Police Officer"
E2. BusinessActor "Charity"
E3. BusinessActor "Family in need"
E4. BusinessProcess "Police Officer points transfer / donation"
E5. BusinessEvent "Transfer decided" (inside E4)
E6. BusinessProcess "Receiver Police Officer selection" (inside E4)
E7. BusinessProcess "Points transfer" (inside E4)
E8. BusinessEvent "Ready for interactions"
E9. BusinessEvent "Donation decided" (inside E4)
E10. BusinessEvent "Points balance updated" (inside E4)
E11. BusinessProcess "Charity selection" (inside E4)
E12. BusinessProcess "Points donation" (inside E4)
E13. BusinessProcess "Charity Storefront interaction" (inside E4)
E14. BusinessEvent "Transfer/Donation delayed" (inside E4)
E15. OrJunction "OR" (inside E4)
E16. OrJunction "OR" (inside E4)
E17. BusinessProcess "Family in need selection" (inside E4)
E18. ApplicationComponent "HeyBlue Store Service"
E19. ApplicationComponent "HeyBlue Mobile"
E20. ApplicationComponent "HeyBlue Web"
E21. ApplicationComponent "HeyBlue Scoring"
E22. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Relationships:
R1. Flow from E6 to E7
R2. Triggering from E7 to E10
R3. Triggering from E12 to E10
R4. Flow from E11 to E12
R5. Flow from E9 to E11
R6. Flow from E14 to E10 "state not changed"
R7. Triggering from E10 to E1 "notification"
R8. Triggering from E10 to E2 "notification"
R9. Triggering from E10 to E8
R10. Triggering from E10 to E3 "notification"
R11. Flow from E13 to E16
R12. Flow from E16 to E14
R13. Flow from E16 to E9
R14. Flow from E15 to E13
R15. Flow from E15 to E5
R16. Flow from E15 to E17
R17. Flow from E5 to E6
R18. Flow from E17 to E12
R19. Flow from E10 to E15
R20. Serving from E19 to E11
R21. Serving from E19 to E6
R22. Serving from E19 to E7
R23. Serving from E19 to E13
R24. Serving from E19 to E17
R25. Serving from E20 to E11
R26. Serving from E20 to E6
R27. Serving from E20 to E7
R28. Serving from E20 to E13
R29. Serving from E20 to E17
R30. Triggering from E1 to E9
R31. Triggering from E1 to E14
R32. Triggering from E1 to E5
R33. Serving from E1 to E7
R34. Serving from E1 to E6
R35. Serving from E1 to E11
R36. Serving from E1 to E12
R37. Serving from E1 to E13
R38. Serving from E18 to E13
R39. Serving from E21 to E12
R40. Serving from E21 to E7
