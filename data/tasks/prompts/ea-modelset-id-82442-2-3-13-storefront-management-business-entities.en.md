Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 10 elements and 10 relationships.
Title: 2.3.13. Storefront management - Business Entities

Elements:
E1. BusinessObject "Content"
E2. BusinessObject "Product"
E3. BusinessObject "Catalog"
E4. BusinessProcess "Storefront management"
E5. BusinessEvent "Ready for storefront creation"
E6. BusinessProcess "Content submission & management" (inside E4)
E7. BusinessEvent "Storefront created"
E8. OrJunction "OR" (inside E4)
E9. BusinessProcess "Catalog management" (inside E4)
E10. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Relationships:
R1. Flow from E5 to E6
R2. Flow from E9 to E6
R3. Flow from E9 to E7
R4. Access with accessType=ReadWrite from E9 to E2 "R/W"
R5. Access with accessType=ReadWrite from E9 to E3 "R/W"
R6. Flow from E6 to E8
R7. Access with accessType=ReadWrite from E6 to E2 "R/W"
R8. Access with accessType=ReadWrite from E6 to E1 "R/W"
R9. Flow from E8 to E9 "retail & municipality only"
R10. Flow from E8 to E7
