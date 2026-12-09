Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 21 elemen dan 27 hubungan.
Judul: 2.3.8. Family in need points redemption - Business Entities

Elemen:
E1. BusinessObject "Track"
E2. BusinessObject "User"
E3. BusinessObject "Catalog"
E4. BusinessObject "Content"
E5. BusinessObject "Product"
E6. BusinessObject "Score"
E7. BusinessProcess "Family in need points redemption"
E8. BusinessEvent "Redemption ignored" (di dalam E7)
E9. BusinessProcess "Nearby retail detection" (di dalam E7)
E10. BusinessEvent "Nearby retail detected" (di dalam E7)
E11. BusinessEvent "Redemption decided" (di dalam E7)
E12. OrJunction "OR" (di dalam E7)
E13. OrJunction "OR" (di dalam E7)
E14. BusinessEvent "Points balance updated" (di dalam E7)
E15. BusinessProcess "Retail Storefront interaction" (di dalam E7)
E16. BusinessProcess "Retail location & selection" (di dalam E7)
E17. BusinessProcess "Points redemption (Retail TX)" (di dalam E7)
E18. OrJunction "OR" (di dalam E7)
E19. OrJunction "OR" (di dalam E7)
E20. BusinessEvent "Redemption delayed" (di dalam E7)
E21. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Hubungan:
R1. Flow dari E14 ke E18
R2. Flow dari E8 ke E14 "state not changed"
R3. Flow dari E18 ke E15
R4. Flow dari E18 ke E9
R5. Triggering dari E17 ke E14
R6. Access dengan accessType=Read dari E17 ke E5 "R"
R7. Access dengan accessType=ReadWrite dari E17 ke E6 "R/W"
R8. Flow dari E13 ke E8
R9. Flow dari E13 ke E11
R10. Triggering dari E9 ke E10
R11. Access dengan accessType=Read dari E9 ke E2 "R"
R12. Access dengan accessType=Read dari E9 ke E1 "R"
R13. Flow dari E20 ke E14 "state not changed"
R14. Flow dari E10 ke E12
R15. Flow dari E15 ke E19
R16. Access dengan accessType=Read dari E15 ke E2 "R"
R17. Access dengan accessType=Read dari E15 ke E5 "R"
R18. Access dengan accessType=Read dari E15 ke E3 "R"
R19. Access dengan accessType=Read dari E15 ke E4 "R"
R20. Flow dari E19 ke E20
R21. Flow dari E19 ke E11
R22. Flow dari E12 ke E13
R23. Flow dari E12 ke E15
R24. Flow dari E16 ke E17
R25. Access dengan accessType=Read dari E16 ke E2 "R"
R26. Flow dari E11 ke E17
R27. Flow dari E11 ke E16
