Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 13 elemen dan 20 hubungan.
Judul: 2.1.13. Storefront management - Application Coverage

Elemen:
E1. BusinessActor "Municipality"
E2. BusinessActor "Charity"
E3. BusinessActor "Retail"
E4. BusinessProcess "Storefront management"
E5. BusinessEvent "Ready for storefront creation"
E6. BusinessProcess "Content submission & management" (di dalam E4)
E7. BusinessEvent "Storefront created"
E8. OrJunction "OR" (di dalam E4)
E9. BusinessProcess "Catalog management" (di dalam E4)
E10. ApplicationComponent "HeyBlue Store Service"
E11. ApplicationComponent "HeyBlue Web"
E12. ApplicationComponent "HeyBlue Catalog Service"
E13. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Hubungan:
R1. Serving dari E2 ke E6
R2. Triggering dari E2 ke E7
R3. Serving dari E3 ke E6
R4. Serving dari E3 ke E9
R5. Triggering dari E3 ke E7
R6. Serving dari E11 ke E6
R7. Serving dari E11 ke E9
R8. Triggering dari E7 ke E3 "notification"
R9. Triggering dari E7 ke E2 "notification"
R10. Triggering dari E7 ke E1 "notification"
R11. Flow dari E5 ke E6
R12. Flow dari E9 ke E6
R13. Flow dari E9 ke E7
R14. Flow dari E6 ke E8
R15. Flow dari E8 ke E9 "retail & municipality only"
R16. Flow dari E8 ke E7
R17. Serving dari E12 ke E9
R18. Serving dari E1 ke E6
R19. Triggering dari E1 ke E7
R20. Serving dari E10 ke E6
