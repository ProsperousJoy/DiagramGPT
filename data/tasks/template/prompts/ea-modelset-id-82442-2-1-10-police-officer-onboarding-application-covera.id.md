Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 40 hubungan.
Judul: 2.1.10. Police Officer onboarding - Application Coverage

Elemen:
E1. BusinessActor "Police Officer"
E2. BusinessProcess "Onboarding"
E3. BusinessProcess "Terms & Conditions acceptance" (di dalam E2)
E4. BusinessEvent "Terms & Conditions accepted" (di dalam E2)
E5. BusinessProcess "Device enrollment" (di dalam E2)
E6. BusinessEvent "Ready for interactions"
E7. BusinessEvent "Police Officer registration accepted"
E8. BusinessProcess "Scoring account creation" (di dalam E2)
E9. BusinessEvent "Score account created" (di dalam E2)
E10. BusinessProcess "Personal & Police Information submission" (di dalam E2)
E11. BusinessProcess "Mail registration acceptance" (di dalam E2)
E12. BusinessEvent "User registration approved" (di dalam E2)
E13. AndJunction "AND" (di dalam E2)
E14. AndJunction "AND" (di dalam E2)
E15. BusinessProcess "Police validation & submission approval" (di dalam E2)
E16. BusinessEvent "Validated & submission approved" (di dalam E2)
E17. BusinessProcess "Device registration" (di dalam E2)
E18. BusinessEvent "Onboarding dropped"
E19. ApplicationComponent "Mail Validator"
E20. ApplicationComponent "HeyBlue Mobile"
E21. ApplicationComponent "ID Validator"
E22. ApplicationComponent "HeyBlue Web"
E23. ApplicationComponent "Device Registrator"
E24. ApplicationComponent "HeyBlue Scoring"
E25. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Hubungan:
R1. Serving dari E20 ke E11
R2. Serving dari E20 ke E3
R3. Serving dari E20 ke E8
R4. Serving dari E20 ke E15
R5. Serving dari E20 ke E17
R6. Serving dari E20 ke E10
R7. Triggering dari E6 ke E1 "notification"
R8. Serving dari E1 ke E3
R9. Triggering dari E1 ke E7
R10. Serving dari E1 ke E11
R11. Serving dari E1 ke E15
R12. Serving dari E21 ke E15
R13. Triggering dari E11 ke E12
R14. Flow dari E4 ke E14
R15. Triggering dari E8 ke E9
R16. Triggering dari E3 ke E4
R17. Triggering dari E3 ke E18 "not accepted"
R18. Flow dari E16 ke E14
R19. Triggering dari E16 ke E1 "notification"
R20. Flow dari E13 ke E3
R21. Flow dari E13 ke E15
R22. Flow dari E14 ke E5
R23. Flow dari E14 ke E17
R24. Triggering dari E9 ke E6
R25. Triggering dari E15 ke E16
R26. Triggering dari E15 ke E18 "not validated"
R27. Flow dari E10 ke E11
R28. Flow dari E12 ke E13
R29. Flow dari E5 ke E17 "redirect to mobile"
R30. Flow dari E17 ke E8
R31. Flow dari E7 ke E10
R32. Serving dari E22 ke E11
R33. Serving dari E22 ke E8
R34. Serving dari E22 ke E3
R35. Serving dari E22 ke E15
R36. Serving dari E22 ke E5
R37. Serving dari E22 ke E10
R38. Serving dari E19 ke E11
R39. Serving dari E23 ke E17
R40. Serving dari E24 ke E8
