Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 19 elements and 35 relationships.
Title: 2.1.6. Device relinking - Application Coverage

Elements:
E1. BusinessActor "Charity"
E2. BusinessActor "Civilian"
E3. BusinessActor "Family in need"
E4. BusinessActor "Police Officer"
E5. BusinessProcess "Device relinking"
E6. BusinessProcess "Device enrollment" (inside E5)
E7. BusinessEvent "Ready for donations"
E8. BusinessProcess "Device information submission" (inside E5)
E9. BusinessEvent "Device information changed" (inside E5)
E10. BusinessEvent "Device relinking option accepted"
E11. AndJunction "AND" (inside E5)
E12. BusinessProcess "Device registration" (inside E5)
E13. BusinessEvent "Device changed" (inside E5)
E14. OrJunction "OR"
E15. BusinessEvent "Ready for interactions"
E16. ApplicationComponent "HeyBlue Web"
E17. ApplicationComponent "HeyBlue Mobile"
E18. ApplicationComponent "Device Registrator"
E19. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Relationships:
R1. Flow from E6 to E12 "redirect to mobile"
R2. Triggering from E12 to E13
R3. Triggering from E8 to E9
R4. Flow from E11 to E12
R5. Flow from E11 to E6
R6. Triggering from E13 to E14
R7. Flow from E9 to E11
R8. Triggering from E1 to E10
R9. Serving from E1 to E8
R10. Serving from E1 to E6
R11. Serving from E1 to E12
R12. Triggering from E2 to E10
R13. Serving from E2 to E8
R14. Serving from E2 to E6
R15. Serving from E2 to E12
R16. Triggering from E3 to E10
R17. Serving from E3 to E8
R18. Serving from E3 to E6
R19. Serving from E3 to E12
R20. Triggering from E4 to E10
R21. Serving from E4 to E8
R22. Serving from E4 to E6
R23. Serving from E4 to E12
R24. Flow from E10 to E8
R25. Serving from E17 to E12
R26. Serving from E17 to E6
R27. Serving from E16 to E6
R28. Serving from E16 to E8
R29. Triggering from E7 to E1 "notification"
R30. Triggering from E7 to E3 "notification"
R31. Triggering from E15 to E4 "notification"
R32. Triggering from E15 to E2 "notification"
R33. Triggering from E14 to E7
R34. Triggering from E14 to E15
R35. Serving from E18 to E12
