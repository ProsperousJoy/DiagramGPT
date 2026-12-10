Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 20 elemen dan 26 hubungan.
Judul: 2.3.10. Police Officer onboarding - Business Entities

Elemen:
E1. BusinessObject "User"
E2. BusinessObject "Score"
E3. BusinessProcess "Onboarding"
E4. BusinessProcess "Terms & Conditions acceptance" (di dalam E3)
E5. BusinessEvent "Terms & Conditions accepted" (di dalam E3)
E6. BusinessProcess "Device enrollment" (di dalam E3)
E7. BusinessEvent "Ready for interactions"
E8. BusinessEvent "Police Officer registration accepted"
E9. BusinessProcess "Scoring account creation" (di dalam E3)
E10. BusinessEvent "Score account created" (di dalam E3)
E11. BusinessProcess "Personal & Police Information submission" (di dalam E3)
E12. BusinessProcess "Mail registration acceptance" (di dalam E3)
E13. BusinessEvent "User registration approved" (di dalam E3)
E14. AndJunction "AND" (di dalam E3)
E15. AndJunction "AND" (di dalam E3)
E16. BusinessProcess "Police validation & submission approval" (di dalam E3)
E17. BusinessEvent "Validated & submission approved" (di dalam E3)
E18. BusinessProcess "Device registration" (di dalam E3)
E19. BusinessEvent "Onboarding dropped"
E20. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Hubungan:
R1. Triggering dari E12 ke E13
R2. Access dengan accessType=ReadWrite dari E12 ke E1 "R/W"
R3. Flow dari E5 ke E15
R4. Triggering dari E9 ke E10
R5. Access dengan accessType=ReadWrite dari E9 ke E1 "R/W"
R6. Access dengan accessType=Write dari E9 ke E2 "W"
R7. Triggering dari E4 ke E5
R8. Triggering dari E4 ke E19 "not accepted"
R9. Access dengan accessType=ReadWrite dari E4 ke E1 "R/W"
R10. Flow dari E17 ke E15
R11. Flow dari E14 ke E4
R12. Flow dari E14 ke E16
R13. Flow dari E15 ke E6
R14. Flow dari E15 ke E18
R15. Triggering dari E10 ke E7
R16. Triggering dari E16 ke E17
R17. Triggering dari E16 ke E19 "not validated"
R18. Access dengan accessType=ReadWrite dari E16 ke E1 "R/W"
R19. Flow dari E11 ke E12
R20. Access dengan accessType=Write dari E11 ke E1 "W"
R21. Flow dari E13 ke E14
R22. Flow dari E6 ke E18 "redirect to mobile"
R23. Access dengan accessType=ReadWrite dari E6 ke E1 "R/W"
R24. Flow dari E18 ke E9
R25. Access dengan accessType=ReadWrite dari E18 ke E1 "R/W"
R26. Flow dari E8 ke E11
