Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 19 elemen dan 35 hubungan.
Judul: 2.1.6. Device relinking - Application Coverage

Elemen:
E1. BusinessActor "Charity"
E2. BusinessActor "Civilian"
E3. BusinessActor "Family in need"
E4. BusinessActor "Police Officer"
E5. BusinessProcess "Device relinking"
E6. BusinessProcess "Device enrollment" (di dalam E5)
E7. BusinessEvent "Ready for donations"
E8. BusinessProcess "Device information submission" (di dalam E5)
E9. BusinessEvent "Device information changed" (di dalam E5)
E10. BusinessEvent "Device relinking option accepted"
E11. AndJunction "AND" (di dalam E5)
E12. BusinessProcess "Device registration" (di dalam E5)
E13. BusinessEvent "Device changed" (di dalam E5)
E14. OrJunction "OR"
E15. BusinessEvent "Ready for interactions"
E16. ApplicationComponent "HeyBlue Web"
E17. ApplicationComponent "HeyBlue Mobile"
E18. ApplicationComponent "Device Registrator"
E19. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Actors and the interactions with the processes and events - How each business process component is covered by the conceptual applications"

Hubungan:
R1. Flow dari E6 ke E12 "redirect to mobile"
R2. Triggering dari E12 ke E13
R3. Triggering dari E8 ke E9
R4. Flow dari E11 ke E12
R5. Flow dari E11 ke E6
R6. Triggering dari E13 ke E14
R7. Flow dari E9 ke E11
R8. Triggering dari E1 ke E10
R9. Serving dari E1 ke E8
R10. Serving dari E1 ke E6
R11. Serving dari E1 ke E12
R12. Triggering dari E2 ke E10
R13. Serving dari E2 ke E8
R14. Serving dari E2 ke E6
R15. Serving dari E2 ke E12
R16. Triggering dari E3 ke E10
R17. Serving dari E3 ke E8
R18. Serving dari E3 ke E6
R19. Serving dari E3 ke E12
R20. Triggering dari E4 ke E10
R21. Serving dari E4 ke E8
R22. Serving dari E4 ke E6
R23. Serving dari E4 ke E12
R24. Flow dari E10 ke E8
R25. Serving dari E17 ke E12
R26. Serving dari E17 ke E6
R27. Serving dari E16 ke E6
R28. Serving dari E16 ke E8
R29. Triggering dari E7 ke E1 "notification"
R30. Triggering dari E7 ke E3 "notification"
R31. Triggering dari E15 ke E4 "notification"
R32. Triggering dari E15 ke E2 "notification"
R33. Triggering dari E14 ke E7
R34. Triggering dari E14 ke E15
R35. Serving dari E18 ke E12
