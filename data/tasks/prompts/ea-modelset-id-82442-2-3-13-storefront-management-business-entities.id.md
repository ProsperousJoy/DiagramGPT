Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 10 elemen dan 10 hubungan.
Judul: 2.3.13. Storefront management - Business Entities

Elemen:
E1. BusinessObject "Content"
E2. BusinessObject "Product"
E3. BusinessObject "Catalog"
E4. BusinessProcess "Storefront management"
E5. BusinessEvent "Ready for storefront creation"
E6. BusinessProcess "Content submission & management" (di dalam E4)
E7. BusinessEvent "Storefront created"
E8. OrJunction "OR" (di dalam E4)
E9. BusinessProcess "Catalog management" (di dalam E4)
E10. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Hubungan:
R1. Flow dari E5 ke E6
R2. Flow dari E9 ke E6
R3. Flow dari E9 ke E7
R4. Access dengan accessType=ReadWrite dari E9 ke E2 "R/W"
R5. Access dengan accessType=ReadWrite dari E9 ke E3 "R/W"
R6. Flow dari E6 ke E8
R7. Access dengan accessType=ReadWrite dari E6 ke E2 "R/W"
R8. Access dengan accessType=ReadWrite dari E6 ke E1 "R/W"
R9. Flow dari E8 ke E9 "retail & municipality only"
R10. Flow dari E8 ke E7
