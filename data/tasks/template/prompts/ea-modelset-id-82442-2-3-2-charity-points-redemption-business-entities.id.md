Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 14 elemen dan 15 hubungan.
Judul: 2.3.2. Charity points redemption - Business Entities

Elemen:
E1. BusinessObject "Product"
E2. BusinessObject "Catalog"
E3. BusinessObject "Content"
E4. BusinessObject "User"
E5. BusinessObject "Score"
E6. BusinessProcess "Charity points redemption"
E7. BusinessEvent "Redemption decided" (di dalam E6)
E8. BusinessProcess "Retail location & selection" (di dalam E6)
E9. BusinessProcess "Points redemption (Retail TX)" (di dalam E6)
E10. BusinessEvent "Points balance updated"
E11. BusinessProcess "Retail Storefront interaction" (di dalam E6)
E12. OrJunction "OR" (di dalam E6)
E13. BusinessEvent "Redemption delayed" (di dalam E6)
E14. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Hubungan:
R1. Flow dari E10 ke E11
R2. Triggering dari E9 ke E10
R3. Access dengan accessType=ReadWrite dari E9 ke E5 "R/W"
R4. Access dengan accessType=Read dari E9 ke E1 "R"
R5. Flow dari E8 ke E9
R6. Access dengan accessType=Read dari E8 ke E4 "R"
R7. Flow dari E12 ke E13
R8. Flow dari E12 ke E7
R9. Flow dari E13 ke E10 "state not changed"
R10. Flow dari E7 ke E8
R11. Flow dari E11 ke E12
R12. Access dengan accessType=Read dari E11 ke E2 "R"
R13. Access dengan accessType=Read dari E11 ke E1 "R"
R14. Access dengan accessType=Read dari E11 ke E4 "R"
R15. Access dengan accessType=Read dari E11 ke E3 "R"
