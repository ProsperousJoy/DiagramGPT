Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 22 elemen dan 32 hubungan.
Judul: 2.3.3. Civilian / Police Officer interaction - Business Entities

Elemen:
E1. BusinessObject "Track"
E2. BusinessObject "User"
E3. BusinessObject "Interaction"
E4. BusinessObject "Score"
E5. BusinessProcess "Interaction"
E6. BusinessProcess "Virtual interaction" (di dalam E5)
E7. BusinessProcess "Points assignment" (di dalam E5)
E8. BusinessEvent "Points balance updated"
E9. BusinessEvent "Interaction accepted" (di dalam E5)
E10. BusinessProcess "Civilian / Police Officer virtual handshake" (di dalam E5)
E11. OrJunction "OR" (di dalam E5)
E12. BusinessEvent "Ready for interactions"
E13. BusinessProcess "Interaction analysis & detection" (di dalam E5)
E14. BusinessEvent "Possible interaction detected" (di dalam E5)
E15. BusinessProcess "Interaction acceptance (both parties)" (di dalam E5)
E16. BusinessProcess "Physical interaction" (di dalam E5)
E17. BusinessEvent "Interaction confirmed" (di dalam E5)
E18. OrJunction "OR" (di dalam E5)
E19. OrJunction "OR" (di dalam E5)
E20. BusinessEvent "Interaction ignored (explicit or timeout)" (di dalam E5)
E21. BusinessProcess "Post on HeyBlue social media" (di dalam E5)
E22. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Hubungan:
R1. Flow dari E12 ke E13
R2. Triggering dari E6 ke E17
R3. Access dengan accessType=Read dari E6 ke E2 "R"
R4. Access dengan accessType=ReadWrite dari E6 ke E3
R5. Flow dari E19 ke E21 "optional"
R6. Flow dari E19 ke E7
R7. Triggering dari E7 ke E8
R8. Access dengan accessType=ReadWrite dari E7 ke E4 "R/W"
R9. Access dengan accessType=ReadWrite dari E7 ke E3 "R/W"
R10. Flow dari E18 ke E20
R11. Flow dari E18 ke E9
R12. Triggering dari E13 ke E14
R13. Access dengan accessType=Read dari E13 ke E1 "R"
R14. Access dengan accessType=Read dari E13 ke E2 "R"
R15. Access dengan accessType=Write dari E13 ke E3 "W"
R16. Flow dari E11 ke E16 "optional"
R17. Flow dari E11 ke E6
R18. Flow dari E15 ke E18
R19. Access dengan accessType=ReadWrite dari E15 ke E3 "R/W"
R20. Access dengan accessType=Read dari E15 ke E2 "R"
R21. Flow dari E9 ke E10
R22. Flow dari E17 ke E19
R23. Triggering dari E16 ke E17
R24. Access dengan accessType=Read dari E16 ke E2 "R"
R25. Access dengan accessType=ReadWrite dari E16 ke E3 "R/W"
R26. Flow dari E21 ke E7
R27. Access dengan accessType=ReadWrite dari E21 ke E3 "R/W"
R28. Flow dari E20 ke E13 "state not changed"
R29. Flow dari E10 ke E11
R30. Access dengan accessType=Read dari E10 ke E2 "R"
R31. Access dengan accessType=Write dari E10 ke E3 "W"
R32. Flow dari E14 ke E15
