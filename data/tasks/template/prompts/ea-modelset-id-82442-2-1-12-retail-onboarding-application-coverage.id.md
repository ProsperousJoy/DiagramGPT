Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 26 hubungan.
Judul: 2.1.12. Retail onboarding - Application Coverage

Elemen:
E1. BusinessActor "Retail"
E2. BusinessProcess "Onboarding"
E3. BusinessProcess "Terms & Conditions acceptance" (di dalam E2)
E4. BusinessEvent "Terms & Conditions accepted" (di dalam E2)
E5. BusinessEvent "Ready for storefront creation"
E6. BusinessEvent "Retail registration accepted"
E7. BusinessProcess "Scoring account creation" (di dalam E2)
E8. BusinessEvent "Score account created" (di dalam E2)
E9. BusinessProcess "Mail registration acceptance" (di dalam E2)
E10. AndJunction "AND" (di dalam E2)
E11. AndJunction "AND" (di dalam E2)
E12. BusinessProcess "Retail validation & submission approval" (di dalam E2)
E13. BusinessEvent "Validated & submission approved" (di dalam E2)
E14. BusinessEvent "Onboarding dropped"
E15. ApplicationComponent "Mail Validator"
E16. ApplicationComponent "ID Validator"
E17. ApplicationComponent "HeyBlue Web"
E18. ApplicationComponent "HeyBlue Scoring"
E19. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Hubungan:
R1. Serving dari E16 ke E12
R2. Flow dari E9 ke E11
R3. Flow dari E4 ke E10
R4. Triggering dari E7 ke E8
R5. Triggering dari E3 ke E14 "not accepted"
R6. Triggering dari E3 ke E4
R7. Flow dari E13 ke E10
R8. Triggering dari E13 ke E1 "notification"
R9. Flow dari E11 ke E3
R10. Flow dari E11 ke E12
R11. Flow dari E10 ke E7
R12. Triggering dari E8 ke E5
R13. Triggering dari E12 ke E14 "not validated"
R14. Triggering dari E12 ke E13
R15. Serving dari E17 ke E7
R16. Serving dari E17 ke E3
R17. Serving dari E17 ke E9
R18. Serving dari E17 ke E12
R19. Triggering dari E1 ke E6
R20. Serving dari E1 ke E9
R21. Serving dari E1 ke E3
R22. Serving dari E1 ke E12
R23. Flow dari E6 ke E9
R24. Triggering dari E5 ke E1 "notification"
R25. Serving dari E18 ke E7
R26. Serving dari E15 ke E9
