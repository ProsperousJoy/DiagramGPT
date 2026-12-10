Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 40 hubungan.
Judul: 2.1.11. Police Officer points transfer / donation - Application Coverage

Elemen:
E1. BusinessActor "Police Officer"
E2. BusinessActor "Charity"
E3. BusinessActor "Family in need"
E4. BusinessProcess "Police Officer points transfer / donation"
E5. BusinessEvent "Transfer decided" (di dalam E4)
E6. BusinessProcess "Receiver Police Officer selection" (di dalam E4)
E7. BusinessProcess "Points transfer" (di dalam E4)
E8. BusinessEvent "Ready for interactions"
E9. BusinessEvent "Donation decided" (di dalam E4)
E10. BusinessEvent "Points balance updated" (di dalam E4)
E11. BusinessProcess "Charity selection" (di dalam E4)
E12. BusinessProcess "Points donation" (di dalam E4)
E13. BusinessProcess "Charity Storefront interaction" (di dalam E4)
E14. BusinessEvent "Transfer/Donation delayed" (di dalam E4)
E15. OrJunction "OR" (di dalam E4)
E16. OrJunction "OR" (di dalam E4)
E17. BusinessProcess "Family in need selection" (di dalam E4)
E18. ApplicationComponent "HeyBlue Store Service"
E19. ApplicationComponent "HeyBlue Mobile"
E20. ApplicationComponent "HeyBlue Web"
E21. ApplicationComponent "HeyBlue Scoring"
E22. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Hubungan:
R1. Flow dari E6 ke E7
R2. Triggering dari E7 ke E10
R3. Triggering dari E12 ke E10
R4. Flow dari E11 ke E12
R5. Flow dari E9 ke E11
R6. Flow dari E14 ke E10 "state not changed"
R7. Triggering dari E10 ke E1 "notification"
R8. Triggering dari E10 ke E2 "notification"
R9. Triggering dari E10 ke E8
R10. Triggering dari E10 ke E3 "notification"
R11. Flow dari E13 ke E16
R12. Flow dari E16 ke E14
R13. Flow dari E16 ke E9
R14. Flow dari E15 ke E13
R15. Flow dari E15 ke E5
R16. Flow dari E15 ke E17
R17. Flow dari E5 ke E6
R18. Flow dari E17 ke E12
R19. Flow dari E10 ke E15
R20. Serving dari E19 ke E11
R21. Serving dari E19 ke E6
R22. Serving dari E19 ke E7
R23. Serving dari E19 ke E13
R24. Serving dari E19 ke E17
R25. Serving dari E20 ke E11
R26. Serving dari E20 ke E6
R27. Serving dari E20 ke E7
R28. Serving dari E20 ke E13
R29. Serving dari E20 ke E17
R30. Triggering dari E1 ke E9
R31. Triggering dari E1 ke E14
R32. Triggering dari E1 ke E5
R33. Serving dari E1 ke E7
R34. Serving dari E1 ke E6
R35. Serving dari E1 ke E11
R36. Serving dari E1 ke E12
R37. Serving dari E1 ke E13
R38. Serving dari E18 ke E13
R39. Serving dari E21 ke E12
R40. Serving dari E21 ke E7
