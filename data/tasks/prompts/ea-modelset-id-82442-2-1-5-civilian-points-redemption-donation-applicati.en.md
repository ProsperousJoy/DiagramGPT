Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 30 elements and 49 relationships.
Title: 2.1.5. Civilian points redemption / donation - Application Coverage

Elements:
E1. BusinessActor "Civilian"
E2. BusinessActor "Retail"
E3. BusinessActor "Charity"
E4. BusinessProcess "Civilian points redemption / donation"
E5. BusinessEvent "Redemption ignored" (inside E4)
E6. OrJunction "OR" (inside E4)
E7. BusinessProcess "Nearby retail detection" (inside E4)
E8. BusinessEvent "Nearby retail detected" (inside E4)
E9. BusinessProcess "Retail Storefront interaction" (inside E4)
E10. BusinessEvent "Redemption decided" (inside E4)
E11. OrJunction "OR" (inside E4)
E12. BusinessEvent "Points balance updated" (inside E4)
E13. BusinessEvent "Ready for interactions"
E14. BusinessEvent "Redemption/Donation decided" (inside E4)
E15. BusinessProcess "Retail location & selection" (inside E4)
E16. BusinessProcess "Points redemption (Retail TX)" (inside E4)
E17. OrJunction "OR" (inside E4)
E18. OrJunction "OR" (inside E4)
E19. BusinessProcess "Retail/Charity Storefront interaction" (inside E4)
E20. OrJunction "OR" (inside E4)
E21. BusinessProcess "Charity selection" (inside E4)
E22. BusinessProcess "Points donation" (inside E4)
E23. BusinessEvent "Redemption/Donation delayed" (inside E4)
E24. ApplicationComponent "HeyBlue Business Rules"
E25. ApplicationComponent "HeyBlue Tracking & Notification"
E26. ApplicationComponent "HeyBlue Store Service"
E27. ApplicationComponent "HeyBlue Mobile"
E28. ApplicationComponent "HeyBlue Web"
E29. ApplicationComponent "HeyBlue Scoring"
E30. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Relationships:
R1. Triggering from E1 to E14
R2. Triggering from E1 to E23
R3. Serving from E1 to E16
R4. Triggering from E1 to E10
R5. Triggering from E1 to E5
R6. Serving from E1 to E19
R7. Serving from E1 to E15
R8. Serving from E1 to E9
R9. Serving from E27 to E16
R10. Serving from E27 to E21
R11. Serving from E27 to E19
R12. Serving from E27 to E15
R13. Serving from E28 to E16
R14. Serving from E28 to E21
R15. Serving from E28 to E19
R16. Serving from E28 to E15
R17. Serving from E2 to E16
R18. Flow from E12 to E17
R19. Flow from E15 to E16
R20. Flow from E17 to E7
R21. Flow from E17 to E19
R22. Flow from E22 to E12
R23. Triggering from E16 to E12
R24. Flow from E18 to E21
R25. Flow from E18 to E15
R26. Flow from E21 to E22
R27. Flow from E23 to E12 "state not changed"
R28. Flow from E14 to E18
R29. Triggering from E8 to E1 "notification"
R30. Flow from E8 to E11
R31. Triggering from E7 to E8
R32. Flow from E10 to E16
R33. Flow from E5 to E12 "state not changed"
R34. Flow from E6 to E5
R35. Flow from E6 to E10
R36. Triggering from E12 to E1 "notification"
R37. Triggering from E12 to E3 "notification"
R38. Triggering from E12 to E13
R39. Flow from E19 to E20
R40. Flow from E20 to E14
R41. Flow from E20 to E23
R42. Flow from E9 to E6
R43. Flow from E11 to E6
R44. Flow from E11 to E9
R45. Serving from E24 to E7
R46. Serving from E25 to E7
R47. Serving from E26 to E19
R48. Serving from E29 to E16
R49. Serving from E29 to E22
