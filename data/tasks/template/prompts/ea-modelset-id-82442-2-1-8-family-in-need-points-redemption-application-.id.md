Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 24 elemen dan 37 hubungan.
Judul: 2.1.8. Family in need points redemption - Application Coverage

Elemen:
E1. BusinessActor "Family in need"
E2. BusinessActor "Retail"
E3. BusinessProcess "Family in need points redemption"
E4. BusinessEvent "Redemption ignored" (di dalam E3)
E5. BusinessProcess "Nearby retail detection" (di dalam E3)
E6. BusinessEvent "Nearby retail detected" (di dalam E3)
E7. BusinessEvent "Redemption decided" (di dalam E3)
E8. OrJunction "OR" (di dalam E3)
E9. OrJunction "OR" (di dalam E3)
E10. BusinessEvent "Points balance updated" (di dalam E3)
E11. BusinessProcess "Retail Storefront interaction" (di dalam E3)
E12. BusinessProcess "Retail location & selection" (di dalam E3)
E13. BusinessProcess "Points redemption (Retail TX)" (di dalam E3)
E14. OrJunction "OR" (di dalam E3)
E15. OrJunction "OR" (di dalam E3)
E16. BusinessEvent "Redemption delayed" (di dalam E3)
E17. ApplicationComponent "HeyBlue Business Rules"
E18. ApplicationComponent "HeyBlue Tracking & Notification"
E19. ApplicationComponent "HeyBlue Store Service"
E20. ApplicationComponent "HeyBlue Catalog Service"
E21. ApplicationComponent "HeyBlue Mobile"
E22. ApplicationComponent "HeyBlue Web"
E23. ApplicationComponent "HeyBlue Scoring"
E24. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Hubungan:
R1. Serving dari E21 ke E13
R2. Serving dari E21 ke E11
R3. Serving dari E21 ke E12
R4. Serving dari E22 ke E13
R5. Serving dari E22 ke E11
R6. Serving dari E22 ke E12
R7. Serving dari E2 ke E13
R8. Flow dari E10 ke E14
R9. Triggering dari E1 ke E16
R10. Serving dari E1 ke E13
R11. Triggering dari E1 ke E12
R12. Triggering dari E1 ke E7
R13. Triggering dari E1 ke E4
R14. Flow dari E4 ke E10 "state not changed"
R15. Flow dari E14 ke E11
R16. Flow dari E14 ke E5
R17. Triggering dari E10 ke E1 "notification"
R18. Triggering dari E13 ke E10
R19. Flow dari E9 ke E4
R20. Flow dari E9 ke E7
R21. Triggering dari E5 ke E6
R22. Flow dari E16 ke E10 "state not changed"
R23. Flow dari E6 ke E8
R24. Triggering dari E6 ke E1 "notification"
R25. Flow dari E11 ke E15
R26. Flow dari E15 ke E16
R27. Flow dari E15 ke E7
R28. Flow dari E8 ke E9
R29. Flow dari E8 ke E11
R30. Flow dari E12 ke E13
R31. Flow dari E7 ke E13
R32. Flow dari E7 ke E12
R33. Serving dari E20 ke E11
R34. Serving dari E17 ke E5
R35. Serving dari E18 ke E5
R36. Serving dari E19 ke E11
R37. Serving dari E23 ke E13
