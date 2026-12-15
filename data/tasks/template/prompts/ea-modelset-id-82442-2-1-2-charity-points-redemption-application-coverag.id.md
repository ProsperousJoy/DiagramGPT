Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 15 elemen dan 23 hubungan.
Judul: 2.1.2. Charity points redemption - Application Coverage

Elemen:
E1. BusinessActor "Charity"
E2. BusinessActor "Retail"
E3. BusinessProcess "Charity points redemption"
E4. BusinessEvent "Redemption decided" (di dalam E3)
E5. BusinessProcess "Retail location & selection" (di dalam E3)
E6. BusinessProcess "Points redemption (Retail TX)" (di dalam E3)
E7. BusinessEvent "Points balance updated"
E8. BusinessProcess "Retail Storefront interaction" (di dalam E3)
E9. OrJunction "OR" (di dalam E3)
E10. BusinessEvent "Redemption delayed" (di dalam E3)
E11. ApplicationComponent "HeyBlue Catalog Service"
E12. ApplicationComponent "HeyBlue Mobile"
E13. ApplicationComponent "HeyBlue Web"
E14. ApplicationComponent "HeyBlue Scoring"
E15. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Hubungan:
R1. Serving dari E12 ke E6
R2. Serving dari E12 ke E5
R3. Serving dari E12 ke E8
R4. Serving dari E13 ke E6
R5. Serving dari E13 ke E5
R6. Serving dari E13 ke E8
R7. Serving dari E2 ke E6
R8. Flow dari E7 ke E8
R9. Triggering dari E1 ke E10
R10. Triggering dari E1 ke E4
R11. Serving dari E1 ke E5
R12. Serving dari E1 ke E6
R13. Serving dari E1 ke E8
R14. Triggering dari E6 ke E7
R15. Flow dari E5 ke E6
R16. Flow dari E9 ke E10
R17. Flow dari E9 ke E4
R18. Flow dari E10 ke E7 "state not changed"
R19. Flow dari E4 ke E5
R20. Flow dari E8 ke E9
R21. Triggering dari E7 ke E1 "notification"
R22. Serving dari E11 ke E8
R23. Serving dari E14 ke E6
