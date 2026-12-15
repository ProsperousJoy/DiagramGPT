Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 44 hubungan.
Judul: 2.1.3. Civilian / Police Officer interaction - Application Coverage

Elemen:
E1. BusinessActor "Civilian"
E2. BusinessActor "Police Officer"
E3. BusinessProcess "Interaction"
E4. BusinessProcess "Virtual interaction" (di dalam E3)
E5. BusinessProcess "Points assignment" (di dalam E3)
E6. BusinessEvent "Points balance updated"
E7. BusinessEvent "Interaction accepted" (di dalam E3)
E8. BusinessProcess "Civilian / Police Officer virtual handshake" (di dalam E3)
E9. OrJunction "OR" (di dalam E3)
E10. BusinessEvent "Ready for interactions"
E11. BusinessProcess "Interaction analysis & detection" (di dalam E3)
E12. BusinessEvent "Possible interaction detected" (di dalam E3)
E13. BusinessProcess "Interaction acceptance (both parties)" (di dalam E3)
E14. BusinessProcess "Physical interaction" (di dalam E3)
E15. BusinessEvent "Interaction confirmed" (di dalam E3)
E16. OrJunction "OR" (di dalam E3)
E17. OrJunction "OR" (di dalam E3)
E18. BusinessEvent "Interaction ignored (explicit or timeout)" (di dalam E3)
E19. BusinessProcess "Post on HeyBlue social media" (di dalam E3)
E20. ApplicationComponent "HeyBlue Business Rules"
E21. ApplicationComponent "HeyBlue Tracking & Notification"
E22. ApplicationComponent "HeyBlue Mobile"
E23. ApplicationComponent "HeyBlue Social Media"
E24. ApplicationComponent "HeyBlue Scoring"
E25. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Hubungan:
R1. Serving dari E1 ke E4
R2. Serving dari E1 ke E14
R3. Serving dari E1 ke E13
R4. Serving dari E1 ke E8
R5. Triggering dari E1 ke E7
R6. Serving dari E22 ke E13
R7. Serving dari E22 ke E14
R8. Serving dari E22 ke E4
R9. Serving dari E22 ke E8
R10. Serving dari E22 ke E12
R11. Serving dari E23 ke E19
R12. Flow dari E10 ke E11
R13. Serving dari E2 ke E4
R14. Serving dari E2 ke E14
R15. Serving dari E2 ke E13
R16. Serving dari E2 ke E8
R17. Triggering dari E2 ke E7
R18. Triggering dari E6 ke E2 "notification"
R19. Triggering dari E6 ke E1 "notification"
R20. Triggering dari E4 ke E15
R21. Flow dari E17 ke E19 "optional"
R22. Flow dari E17 ke E5
R23. Triggering dari E5 ke E6
R24. Flow dari E16 ke E18
R25. Flow dari E16 ke E7
R26. Triggering dari E11 ke E12
R27. Flow dari E9 ke E14 "optional"
R28. Flow dari E9 ke E4
R29. Flow dari E13 ke E16
R30. Flow dari E7 ke E8
R31. Flow dari E15 ke E17
R32. Triggering dari E15 ke E2 "notification"
R33. Triggering dari E15 ke E1 "notification"
R34. Triggering dari E14 ke E15
R35. Flow dari E19 ke E5
R36. Flow dari E18 ke E11 "state not changed"
R37. Flow dari E8 ke E9
R38. Triggering dari E12 ke E1 "notification"
R39. Triggering dari E12 ke E2 "notification"
R40. Flow dari E12 ke E13
R41. Serving dari E20 ke E11
R42. Serving dari E21 ke E13
R43. Serving dari E21 ke E11
R44. Serving dari E24 ke E5
