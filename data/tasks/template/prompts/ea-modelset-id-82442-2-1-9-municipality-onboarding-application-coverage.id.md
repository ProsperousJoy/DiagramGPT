Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 34 hubungan.
Judul: 2.1.9. Municipality onboarding - Application Coverage

Elemen:
E1. BusinessActor "Municipality"
E2. BusinessProcess "Onboarding"
E3. BusinessProcess "Terms & Conditions acceptance" (di dalam E2)
E4. BusinessEvent "Terms & Conditions accepted" (di dalam E2)
E5. BusinessEvent "Municipality registration accepted"
E6. BusinessEvent "Ready for storefront creation"
E7. BusinessProcess "Municipality information submission" (di dalam E2)
E8. BusinessProcess "Mail registration acceptance" (di dalam E2)
E9. BusinessEvent "User registration approved" (di dalam E2)
E10. BusinessProcess "Scoring account creation" (di dalam E2)
E11. BusinessEvent "Score account created" (di dalam E2)
E12. AndJunction "AND" (di dalam E2)
E13. AndJunction "AND" (di dalam E2)
E14. BusinessProcess "Municipality validation & submission approval" (di dalam E2)
E15. BusinessEvent "Validated & submission approved" (di dalam E2)
E16. BusinessEvent "Onboarding dropped"
E17. ApplicationComponent "Mail Validator"
E18. ApplicationComponent "HeyBlue Mobile"
E19. ApplicationComponent "ID Validator"
E20. ApplicationComponent "HeyBlue Web"
E21. ApplicationComponent "HeyBlue Scoring"
E22. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Hubungan:
R1. Serving dari E18 ke E8
R2. Serving dari E18 ke E3
R3. Serving dari E18 ke E10
R4. Serving dari E18 ke E7
R5. Serving dari E18 ke E14
R6. Serving dari E19 ke E14
R7. Triggering dari E8 ke E9
R8. Flow dari E4 ke E13
R9. Triggering dari E10 ke E11
R10. Triggering dari E3 ke E16 "not accepted"
R11. Triggering dari E3 ke E4
R12. Triggering dari E15 ke E1 "notifications"
R13. Flow dari E15 ke E13
R14. Flow dari E12 ke E3
R15. Flow dari E12 ke E14
R16. Flow dari E13 ke E10
R17. Triggering dari E11 ke E6
R18. Flow dari E9 ke E12
R19. Flow dari E7 ke E8
R20. Triggering dari E14 ke E15
R21. Triggering dari E14 ke E16 "not validated"
R22. Serving dari E20 ke E10
R23. Serving dari E20 ke E3
R24. Serving dari E20 ke E8
R25. Serving dari E20 ke E7
R26. Serving dari E20 ke E14
R27. Serving dari E17 ke E8
R28. Serving dari E1 ke E3
R29. Serving dari E1 ke E8
R30. Triggering dari E1 ke E5
R31. Serving dari E1 ke E14
R32. Flow dari E5 ke E7
R33. Serving dari E21 ke E10
R34. Triggering dari E6 ke E1 "notifications"
