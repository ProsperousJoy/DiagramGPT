Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 27 elements and 38 relationships.
Title: 2.3.5. Civilian points redemption / donation - Business Entities

Elements:
E1. BusinessObject "Track"
E2. BusinessObject "User"
E3. BusinessObject "Catalog"
E4. BusinessObject "Product"
E5. BusinessObject "Content"
E6. BusinessObject "Score"
E7. BusinessProcess "Civilian points redemption / donation"
E8. BusinessEvent "Redemption ignored" (inside E7)
E9. OrJunction "OR" (inside E7)
E10. BusinessProcess "Nearby retail detection" (inside E7)
E11. BusinessEvent "Nearby retail detected" (inside E7)
E12. BusinessProcess "Retail Storefront interaction" (inside E7)
E13. BusinessEvent "Redemption decided" (inside E7)
E14. OrJunction "OR" (inside E7)
E15. BusinessEvent "Points balance updated" (inside E7)
E16. BusinessEvent "Ready for interactions"
E17. BusinessEvent "Redemption/Donation decided" (inside E7)
E18. BusinessProcess "Retail location & selection" (inside E7)
E19. BusinessProcess "Points redemption (Retail TX)" (inside E7)
E20. OrJunction "OR" (inside E7)
E21. OrJunction "OR" (inside E7)
E22. BusinessProcess "Retail/Charity Storefront interaction" (inside E7)
E23. OrJunction "OR" (inside E7)
E24. BusinessProcess "Charity selection" (inside E7)
E25. BusinessProcess "Points donation" (inside E7)
E26. BusinessEvent "Redemption/Donation delayed" (inside E7)
E27. Label "For the represented business flow, this view describes: - Main business process and the flow through its activities - Main events represented as significant state changes - Main business entities and the access relations with the process components affecting them"

Relationships:
R1. Flow from E15 to E20
R2. Flow from E18 to E19
R3. Access with accessType=Read from E18 to E2 "R"
R4. Flow from E20 to E10
R5. Flow from E20 to E22
R6. Flow from E25 to E15
R7. Access with accessType=ReadWrite from E25 to E6 "R/W"
R8. Triggering from E19 to E15
R9. Access with accessType=ReadWrite from E19 to E6 "R/W"
R10. Flow from E21 to E24
R11. Flow from E21 to E18
R12. Flow from E24 to E25
R13. Access with accessType=Read from E24 to E2 "R"
R14. Flow from E26 to E15 "state not changed"
R15. Flow from E17 to E21
R16. Flow from E11 to E14
R17. Triggering from E10 to E11
R18. Access with accessType=Read from E10 to E2 "R"
R19. Access with accessType=Read from E10 to E1 "R"
R20. Flow from E13 to E19
R21. Flow from E8 to E15 "state not changed"
R22. Flow from E9 to E8
R23. Flow from E9 to E13
R24. Triggering from E15 to E16
R25. Flow from E22 to E23
R26. Access with accessType=Read from E22 to E2 "R"
R27. Access with accessType=Read from E22 to E4 "R"
R28. Access with accessType=Read from E22 to E3
R29. Access with accessType=Read from E22 to E5 "R"
R30. Flow from E23 to E17
R31. Flow from E23 to E26
R32. Flow from E12 to E9
R33. Access with accessType=Read from E12 to E2 "R"
R34. Access with accessType=Read from E12 to E3 "R"
R35. Access with accessType=Read from E12 to E4 "R"
R36. Access with accessType=Read from E12 to E5 "R"
R37. Flow from E14 to E9
R38. Flow from E14 to E12
