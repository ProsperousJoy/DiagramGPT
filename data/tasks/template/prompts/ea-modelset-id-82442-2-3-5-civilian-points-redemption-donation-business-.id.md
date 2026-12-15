Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 27 elemen dan 38 hubungan.
Judul: 2.3.5. Civilian points redemption / donation - Business Entities

Elemen:
E1. BusinessObject "Track"
E2. BusinessObject "User"
E3. BusinessObject "Catalog"
E4. BusinessObject "Product"
E5. BusinessObject "Content"
E6. BusinessObject "Score"
E7. BusinessProcess "Civilian points redemption / donation"
E8. BusinessEvent "Redemption ignored" (di dalam E7)
E9. OrJunction "OR" (di dalam E7)
E10. BusinessProcess "Nearby retail detection" (di dalam E7)
E11. BusinessEvent "Nearby retail detected" (di dalam E7)
E12. BusinessProcess "Retail Storefront interaction" (di dalam E7)
E13. BusinessEvent "Redemption decided" (di dalam E7)
E14. OrJunction "OR" (di dalam E7)
E15. BusinessEvent "Points balance updated" (di dalam E7)
E16. BusinessEvent "Ready for interactions"
E17. BusinessEvent "Redemption/Donation decided" (di dalam E7)
E18. BusinessProcess "Retail location & selection" (di dalam E7)
E19. BusinessProcess "Points redemption (Retail TX)" (di dalam E7)
E20. OrJunction "OR" (di dalam E7)
E21. OrJunction "OR" (di dalam E7)
E22. BusinessProcess "Retail/Charity Storefront interaction" (di dalam E7)
E23. OrJunction "OR" (di dalam E7)
E24. BusinessProcess "Charity selection" (di dalam E7)
E25. BusinessProcess "Points donation" (di dalam E7)
E26. BusinessEvent "Redemption/Donation delayed" (di dalam E7)
E27. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Hubungan:
R1. Flow dari E15 ke E20
R2. Flow dari E18 ke E19
R3. Access dengan accessType=Read dari E18 ke E2 "R"
R4. Flow dari E20 ke E10
R5. Flow dari E20 ke E22
R6. Flow dari E25 ke E15
R7. Access dengan accessType=ReadWrite dari E25 ke E6 "R/W"
R8. Triggering dari E19 ke E15
R9. Access dengan accessType=ReadWrite dari E19 ke E6 "R/W"
R10. Flow dari E21 ke E24
R11. Flow dari E21 ke E18
R12. Flow dari E24 ke E25
R13. Access dengan accessType=Read dari E24 ke E2 "R"
R14. Flow dari E26 ke E15 "state not changed"
R15. Flow dari E17 ke E21
R16. Flow dari E11 ke E14
R17. Triggering dari E10 ke E11
R18. Access dengan accessType=Read dari E10 ke E2 "R"
R19. Access dengan accessType=Read dari E10 ke E1 "R"
R20. Flow dari E13 ke E19
R21. Flow dari E8 ke E15 "state not changed"
R22. Flow dari E9 ke E8
R23. Flow dari E9 ke E13
R24. Triggering dari E15 ke E16
R25. Flow dari E22 ke E23
R26. Access dengan accessType=Read dari E22 ke E2 "R"
R27. Access dengan accessType=Read dari E22 ke E4 "R"
R28. Access dengan accessType=Read dari E22 ke E3
R29. Access dengan accessType=Read dari E22 ke E5 "R"
R30. Flow dari E23 ke E17
R31. Flow dari E23 ke E26
R32. Flow dari E12 ke E9
R33. Access dengan accessType=Read dari E12 ke E2 "R"
R34. Access dengan accessType=Read dari E12 ke E3 "R"
R35. Access dengan accessType=Read dari E12 ke E4 "R"
R36. Access dengan accessType=Read dari E12 ke E5 "R"
R37. Flow dari E14 ke E9
R38. Flow dari E14 ke E12
