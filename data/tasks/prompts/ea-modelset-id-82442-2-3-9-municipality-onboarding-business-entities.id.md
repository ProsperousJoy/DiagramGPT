Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 21 hubungan.
Judul: 2.3.9. Municipality onboarding - Business Entities

Elemen:
E1. BusinessObject "User"
E2. BusinessObject "Score"
E3. BusinessProcess "Onboarding"
E4. BusinessProcess "Terms & Conditions acceptance" (di dalam E3)
E5. BusinessEvent "Terms & Conditions accepted" (di dalam E3)
E6. BusinessEvent "Municipality registration accepted"
E7. BusinessEvent "Ready for storefront creation"
E8. BusinessProcess "Municipality information submission" (di dalam E3)
E9. BusinessProcess "Mail registration acceptance" (di dalam E3)
E10. BusinessEvent "User registration approved" (di dalam E3)
E11. BusinessProcess "Scoring account creation" (di dalam E3)
E12. BusinessEvent "Score account created" (di dalam E3)
E13. AndJunction "AND" (di dalam E3)
E14. AndJunction "AND" (di dalam E3)
E15. BusinessProcess "Municipality validation & submission approval" (di dalam E3)
E16. BusinessEvent "Validated & submission approved" (di dalam E3)
E17. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"
E18. BusinessEvent "Onboarding dropped"

Hubungan:
R1. Triggering dari E9 ke E10
R2. Access dengan accessType=ReadWrite dari E9 ke E1 "R/W"
R3. Flow dari E5 ke E14
R4. Triggering dari E11 ke E12
R5. Access dengan accessType=Write dari E11 ke E2 "W"
R6. Access dengan accessType=ReadWrite dari E11 ke E1 "R/W"
R7. Triggering dari E4 ke E18 "not accepted"
R8. Triggering dari E4 ke E5
R9. Access dengan accessType=ReadWrite dari E4 ke E1 "R/W"
R10. Flow dari E16 ke E14
R11. Flow dari E13 ke E4
R12. Flow dari E13 ke E15
R13. Flow dari E14 ke E11
R14. Triggering dari E12 ke E7
R15. Flow dari E10 ke E13
R16. Flow dari E8 ke E9
R17. Access dengan accessType=Write dari E8 ke E1 "W"
R18. Triggering dari E15 ke E16
R19. Triggering dari E15 ke E18 "not validated"
R20. Access dengan accessType=Write dari E15 ke E1 "W"
R21. Flow dari E6 ke E8
