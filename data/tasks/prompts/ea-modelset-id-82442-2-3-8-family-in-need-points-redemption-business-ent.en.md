Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 21 elements and 27 relationships.
Title: 2.3.8. Family in need points redemption - Business Entities

Elements:
E1. BusinessObject "Track"
E2. BusinessObject "User"
E3. BusinessObject "Catalog"
E4. BusinessObject "Content"
E5. BusinessObject "Product"
E6. BusinessObject "Score"
E7. BusinessProcess "Family in need points redemption"
E8. BusinessEvent "Redemption ignored" (inside E7)
E9. BusinessProcess "Nearby retail detection" (inside E7)
E10. BusinessEvent "Nearby retail detected" (inside E7)
E11. BusinessEvent "Redemption decided" (inside E7)
E12. OrJunction "OR" (inside E7)
E13. OrJunction "OR" (inside E7)
E14. BusinessEvent "Points balance updated" (inside E7)
E15. BusinessProcess "Retail Storefront interaction" (inside E7)
E16. BusinessProcess "Retail location & selection" (inside E7)
E17. BusinessProcess "Points redemption (Retail TX)" (inside E7)
E18. OrJunction "OR" (inside E7)
E19. OrJunction "OR" (inside E7)
E20. BusinessEvent "Redemption delayed" (inside E7)
E21. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Relationships:
R1. Flow from E14 to E18
R2. Flow from E8 to E14 "state not changed"
R3. Flow from E18 to E15
R4. Flow from E18 to E9
R5. Triggering from E17 to E14
R6. Access with accessType=Read from E17 to E5 "R"
R7. Access with accessType=ReadWrite from E17 to E6 "R/W"
R8. Flow from E13 to E8
R9. Flow from E13 to E11
R10. Triggering from E9 to E10
R11. Access with accessType=Read from E9 to E2 "R"
R12. Access with accessType=Read from E9 to E1 "R"
R13. Flow from E20 to E14 "state not changed"
R14. Flow from E10 to E12
R15. Flow from E15 to E19
R16. Access with accessType=Read from E15 to E2 "R"
R17. Access with accessType=Read from E15 to E5 "R"
R18. Access with accessType=Read from E15 to E3 "R"
R19. Access with accessType=Read from E15 to E4 "R"
R20. Flow from E19 to E20
R21. Flow from E19 to E11
R22. Flow from E12 to E13
R23. Flow from E12 to E15
R24. Flow from E16 to E17
R25. Access with accessType=Read from E16 to E2 "R"
R26. Flow from E11 to E17
R27. Flow from E11 to E16
