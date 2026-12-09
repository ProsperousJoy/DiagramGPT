Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 30 elemen dan 49 hubungan.
Judul: 2.1.5. Civilian points redemption / donation - Application Coverage

Elemen:
E1. BusinessActor "Civilian"
E2. BusinessActor "Retail"
E3. BusinessActor "Charity"
E4. BusinessProcess "Civilian points redemption / donation"
E5. BusinessEvent "Redemption ignored" (di dalam E4)
E6. OrJunction "OR" (di dalam E4)
E7. BusinessProcess "Nearby retail detection" (di dalam E4)
E8. BusinessEvent "Nearby retail detected" (di dalam E4)
E9. BusinessProcess "Retail Storefront interaction" (di dalam E4)
E10. BusinessEvent "Redemption decided" (di dalam E4)
E11. OrJunction "OR" (di dalam E4)
E12. BusinessEvent "Points balance updated" (di dalam E4)
E13. BusinessEvent "Ready for interactions"
E14. BusinessEvent "Redemption/Donation decided" (di dalam E4)
E15. BusinessProcess "Retail location & selection" (di dalam E4)
E16. BusinessProcess "Points redemption (Retail TX)" (di dalam E4)
E17. OrJunction "OR" (di dalam E4)
E18. OrJunction "OR" (di dalam E4)
E19. BusinessProcess "Retail/Charity Storefront interaction" (di dalam E4)
E20. OrJunction "OR" (di dalam E4)
E21. BusinessProcess "Charity selection" (di dalam E4)
E22. BusinessProcess "Points donation" (di dalam E4)
E23. BusinessEvent "Redemption/Donation delayed" (di dalam E4)
E24. ApplicationComponent "HeyBlue Business Rules"
E25. ApplicationComponent "HeyBlue Tracking & Notification"
E26. ApplicationComponent "HeyBlue Store Service"
E27. ApplicationComponent "HeyBlue Mobile"
E28. ApplicationComponent "HeyBlue Web"
E29. ApplicationComponent "HeyBlue Scoring"
E30. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Hubungan:
R1. Triggering dari E1 ke E14
R2. Triggering dari E1 ke E23
R3. Serving dari E1 ke E16
R4. Triggering dari E1 ke E10
R5. Triggering dari E1 ke E5
R6. Serving dari E1 ke E19
R7. Serving dari E1 ke E15
R8. Serving dari E1 ke E9
R9. Serving dari E27 ke E16
R10. Serving dari E27 ke E21
R11. Serving dari E27 ke E19
R12. Serving dari E27 ke E15
R13. Serving dari E28 ke E16
R14. Serving dari E28 ke E21
R15. Serving dari E28 ke E19
R16. Serving dari E28 ke E15
R17. Serving dari E2 ke E16
R18. Flow dari E12 ke E17
R19. Flow dari E15 ke E16
R20. Flow dari E17 ke E7
R21. Flow dari E17 ke E19
R22. Flow dari E22 ke E12
R23. Triggering dari E16 ke E12
R24. Flow dari E18 ke E21
R25. Flow dari E18 ke E15
R26. Flow dari E21 ke E22
R27. Flow dari E23 ke E12 "state not changed"
R28. Flow dari E14 ke E18
R29. Triggering dari E8 ke E1 "notification"
R30. Flow dari E8 ke E11
R31. Triggering dari E7 ke E8
R32. Flow dari E10 ke E16
R33. Flow dari E5 ke E12 "state not changed"
R34. Flow dari E6 ke E5
R35. Flow dari E6 ke E10
R36. Triggering dari E12 ke E1 "notification"
R37. Triggering dari E12 ke E3 "notification"
R38. Triggering dari E12 ke E13
R39. Flow dari E19 ke E20
R40. Flow dari E20 ke E14
R41. Flow dari E20 ke E23
R42. Flow dari E9 ke E6
R43. Flow dari E11 ke E6
R44. Flow dari E11 ke E9
R45. Serving dari E24 ke E7
R46. Serving dari E25 ke E7
R47. Serving dari E26 ke E19
R48. Serving dari E29 ke E16
R49. Serving dari E29 ke E22
