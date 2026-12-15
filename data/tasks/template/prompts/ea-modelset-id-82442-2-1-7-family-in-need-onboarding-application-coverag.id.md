Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 25 elemen dan 40 hubungan.
Judul: 2.1.7. Family in need onboarding - Application Coverage

Elemen:
E1. BusinessActor "Family in need"
E2. BusinessProcess "Onboarding"
E3. BusinessProcess "Terms & Conditions acceptance" (di dalam E2)
E4. BusinessEvent "Terms & Conditions accepted" (di dalam E2)
E5. BusinessProcess "Device enrollment" (di dalam E2)
E6. BusinessEvent "Family in need registration accepted"
E7. BusinessProcess "Scoring account creation" (di dalam E2)
E8. BusinessEvent "Score account created" (di dalam E2)
E9. BusinessEvent "Ready for donations"
E10. BusinessProcess "Family in need information submission" (di dalam E2)
E11. BusinessProcess "Mail registration acceptance" (di dalam E2)
E12. BusinessEvent "User registration approved" (di dalam E2)
E13. AndJunction "AND" (di dalam E2)
E14. AndJunction "AND" (di dalam E2)
E15. BusinessProcess "Family in need validation & submission approval" (di dalam E2)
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
R3. Serving dari E20 ke E7
R4. Serving dari E20 ke E15
R5. Serving dari E20 ke E17
R6. Serving dari E20 ke E10
R7. Serving dari E21 ke E15
R8. Triggering dari E11 ke E12
R9. Flow dari E4 ke E14
R10. Triggering dari E7 ke E8
R11. Triggering dari E3 ke E18 "not accepted"
R12. Triggering dari E3 ke E4
R13. Flow dari E16 ke E14
R14. Triggering dari E16 ke E1 "notification"
R15. Flow dari E13 ke E3
R16. Flow dari E13 ke E15
R17. Flow dari E14 ke E5
R18. Flow dari E14 ke E17
R19. Triggering dari E8 ke E9
R20. Triggering dari E15 ke E16
R21. Triggering dari E15 ke E18 "not validated"
R22. Flow dari E12 ke E13
R23. Flow dari E10 ke E11
R24. Flow dari E5 ke E17 "redirect to mobile"
R25. Flow dari E17 ke E7
R26. Serving dari E1 ke E3
R27. Serving dari E1 ke E11
R28. Triggering dari E1 ke E6
R29. Serving dari E1 ke E15
R30. Triggering dari E9 ke E1 "notification"
R31. Flow dari E6 ke E10
R32. Serving dari E22 ke E7
R33. Serving dari E22 ke E3
R34. Serving dari E22 ke E11
R35. Serving dari E22 ke E15
R36. Serving dari E22 ke E5
R37. Serving dari E22 ke E10
R38. Serving dari E23 ke E17
R39. Serving dari E19 ke E11
R40. Serving dari E24 ke E7
