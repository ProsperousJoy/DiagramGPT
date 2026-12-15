Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 14 elements and 15 relationships.
Title: 2.3.2. Charity points redemption - Business Entities

Elements:
E1. BusinessObject "Product"
E2. BusinessObject "Catalog"
E3. BusinessObject "Content"
E4. BusinessObject "User"
E5. BusinessObject "Score"
E6. BusinessProcess "Charity points redemption"
E7. BusinessEvent "Redemption decided" (inside E6)
E8. BusinessProcess "Retail location & selection" (inside E6)
E9. BusinessProcess "Points redemption (Retail TX)" (inside E6)
E10. BusinessEvent "Points balance updated"
E11. BusinessProcess "Retail Storefront interaction" (inside E6)
E12. OrJunction "OR" (inside E6)
E13. BusinessEvent "Redemption delayed" (inside E6)
E14. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Relationships:
R1. Flow from E10 to E11
R2. Triggering from E9 to E10
R3. Access with accessType=ReadWrite from E9 to E5 "R/W"
R4. Access with accessType=Read from E9 to E1 "R"
R5. Flow from E8 to E9
R6. Access with accessType=Read from E8 to E4 "R"
R7. Flow from E12 to E13
R8. Flow from E12 to E7
R9. Flow from E13 to E10 "state not changed"
R10. Flow from E7 to E8
R11. Flow from E11 to E12
R12. Access with accessType=Read from E11 to E2 "R"
R13. Access with accessType=Read from E11 to E1 "R"
R14. Access with accessType=Read from E11 to E4 "R"
R15. Access with accessType=Read from E11 to E3 "R"
