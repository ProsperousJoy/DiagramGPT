Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 16 elemen dan 18 hubungan.
Judul: 2.3.12. Retail onboarding - Business Entities

Elemen:
E1. BusinessObject "User"
E2. BusinessObject "Score"
E3. BusinessProcess "Onboarding"
E4. BusinessProcess "Terms & Conditions acceptance" (di dalam E3)
E5. BusinessEvent "Terms & Conditions accepted" (di dalam E3)
E6. BusinessEvent "Ready for storefront creation"
E7. BusinessEvent "Retail registration accepted"
E8. BusinessProcess "Scoring account creation" (di dalam E3)
E9. BusinessEvent "Score account created" (di dalam E3)
E10. BusinessProcess "Mail registration acceptance" (di dalam E3)
E11. AndJunction "AND" (di dalam E3)
E12. AndJunction "AND" (di dalam E3)
E13. BusinessProcess "Retail validation & submission approval" (di dalam E3)
E14. BusinessEvent "Validated & submission approved" (di dalam E3)
E15. BusinessEvent "Onboarding dropped"
E16. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Hubungan:
R1. Flow dari E10 ke E12
R2. Access dengan accessType=ReadWrite dari E10 ke E1 "R/W"
R3. Flow dari E5 ke E11
R4. Triggering dari E8 ke E9
R5. Access dengan accessType=ReadWrite dari E8 ke E1 "R/W"
R6. Access dengan accessType=Write dari E8 ke E2 "W"
R7. Triggering dari E4 ke E15 "not accepted"
R8. Triggering dari E4 ke E5
R9. Access dengan accessType=ReadWrite dari E4 ke E1 "R/W"
R10. Flow dari E14 ke E11
R11. Flow dari E12 ke E4
R12. Flow dari E12 ke E13
R13. Flow dari E11 ke E8
R14. Triggering dari E9 ke E6
R15. Triggering dari E13 ke E15 "not validated"
R16. Triggering dari E13 ke E14
R17. Access dengan accessType=ReadWrite dari E13 ke E1 "R/W"
R18. Flow dari E7 ke E10
