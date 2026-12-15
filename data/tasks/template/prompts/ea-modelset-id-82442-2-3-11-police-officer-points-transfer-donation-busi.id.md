Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 18 elemen dan 23 hubungan.
Judul: 2.3.11. Police Officer points transfer / donation - Business Entities

Elemen:
E1. BusinessObject "Content"
E2. BusinessObject "User"
E3. BusinessObject "Score"
E4. BusinessProcess "Police Officer points transfer / donation"
E5. BusinessEvent "Transfer decided" (di dalam E4)
E6. BusinessProcess "Receiver Police Officer selection" (di dalam E4)
E7. BusinessProcess "Points transfer" (di dalam E4)
E8. BusinessEvent "Ready for interactions"
E9. BusinessEvent "Donation decided" (di dalam E4)
E10. BusinessEvent "Points balance updated" (di dalam E4)
E11. BusinessProcess "Charity selection" (di dalam E4)
E12. BusinessProcess "Points donation" (di dalam E4)
E13. BusinessProcess "Charity Storefront interaction" (di dalam E4)
E14. BusinessEvent "Transfer/Donation delayed" (di dalam E4)
E15. OrJunction "OR" (di dalam E4)
E16. OrJunction "OR" (di dalam E4)
E17. BusinessProcess "Family in need selection" (di dalam E4)
E18. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Hubungan:
R1. Flow dari E6 ke E7
R2. Access dengan accessType=Read dari E6 ke E2 "R"
R3. Triggering dari E7 ke E10
R4. Access dengan accessType=ReadWrite dari E7 ke E3 "R/W"
R5. Triggering dari E12 ke E10
R6. Access dengan accessType=ReadWrite dari E12 ke E3 "R/W"
R7. Flow dari E11 ke E12
R8. Access dengan accessType=Read dari E11 ke E2 "R"
R9. Flow dari E9 ke E11
R10. Flow dari E14 ke E10 "state not changed"
R11. Triggering dari E10 ke E8
R12. Flow dari E13 ke E16
R13. Access dengan accessType=Read dari E13 ke E2 "R"
R14. Access dengan accessType=Read dari E13 ke E1 "R"
R15. Flow dari E16 ke E14
R16. Flow dari E16 ke E9
R17. Flow dari E15 ke E13
R18. Flow dari E15 ke E5
R19. Flow dari E15 ke E17
R20. Flow dari E5 ke E6
R21. Flow dari E17 ke E12
R22. Access dengan accessType=Read dari E17 ke E2 "R"
R23. Flow dari E10 ke E15
