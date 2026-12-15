Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 25 elements and 44 relationships.
Title: 2.1.3. Civilian / Police Officer interaction - Application Coverage

Elements:
E1. BusinessActor "Civilian"
E2. BusinessActor "Police Officer"
E3. BusinessProcess "Interaction"
E4. BusinessProcess "Virtual interaction" (inside E3)
E5. BusinessProcess "Points assignment" (inside E3)
E6. BusinessEvent "Points balance updated"
E7. BusinessEvent "Interaction accepted" (inside E3)
E8. BusinessProcess "Civilian / Police Officer virtual handshake" (inside E3)
E9. OrJunction "OR" (inside E3)
E10. BusinessEvent "Ready for interactions"
E11. BusinessProcess "Interaction analysis & detection" (inside E3)
E12. BusinessEvent "Possible interaction detected" (inside E3)
E13. BusinessProcess "Interaction acceptance (both parties)" (inside E3)
E14. BusinessProcess "Physical interaction" (inside E3)
E15. BusinessEvent "Interaction confirmed" (inside E3)
E16. OrJunction "OR" (inside E3)
E17. OrJunction "OR" (inside E3)
E18. BusinessEvent "Interaction ignored (explicit or timeout)" (inside E3)
E19. BusinessProcess "Post on HeyBlue social media" (inside E3)
E20. ApplicationComponent "HeyBlue Business Rules"
E21. ApplicationComponent "HeyBlue Tracking & Notification"
E22. ApplicationComponent "HeyBlue Mobile"
E23. ApplicationComponent "HeyBlue Social Media"
E24. ApplicationComponent "HeyBlue Scoring"
E25. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Relationships:
R1. Serving from E1 to E4
R2. Serving from E1 to E14
R3. Serving from E1 to E13
R4. Serving from E1 to E8
R5. Triggering from E1 to E7
R6. Serving from E22 to E13
R7. Serving from E22 to E14
R8. Serving from E22 to E4
R9. Serving from E22 to E8
R10. Serving from E22 to E12
R11. Serving from E23 to E19
R12. Flow from E10 to E11
R13. Serving from E2 to E4
R14. Serving from E2 to E14
R15. Serving from E2 to E13
R16. Serving from E2 to E8
R17. Triggering from E2 to E7
R18. Triggering from E6 to E2 "notification"
R19. Triggering from E6 to E1 "notification"
R20. Triggering from E4 to E15
R21. Flow from E17 to E19 "optional"
R22. Flow from E17 to E5
R23. Triggering from E5 to E6
R24. Flow from E16 to E18
R25. Flow from E16 to E7
R26. Triggering from E11 to E12
R27. Flow from E9 to E14 "optional"
R28. Flow from E9 to E4
R29. Flow from E13 to E16
R30. Flow from E7 to E8
R31. Flow from E15 to E17
R32. Triggering from E15 to E2 "notification"
R33. Triggering from E15 to E1 "notification"
R34. Triggering from E14 to E15
R35. Flow from E19 to E5
R36. Flow from E18 to E11 "state not changed"
R37. Flow from E8 to E9
R38. Triggering from E12 to E1 "notification"
R39. Triggering from E12 to E2 "notification"
R40. Flow from E12 to E13
R41. Serving from E20 to E11
R42. Serving from E21 to E13
R43. Serving from E21 to E11
R44. Serving from E24 to E5
