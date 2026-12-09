Draw the following UML diagram in UML XMI. It has 29 elements and 11 relationships.
Title: Class Diagram

Elements:
E1. Class "Player"
E2. Class "Hand"
E3. Operation "print" (inside E2)
E4. Operation "putCard" (inside E2)
E5. Operation "takeCard" (inside E2)
E6. Class "Card"
E7. Enumeration "Color"
E8. EnumerationLiteral "Or" (inside E7)
E9. EnumerationLiteral "Epée" (inside E7)
E10. EnumerationLiteral "Coupe" (inside E7)
E11. EnumerationLiteral "Baton" (inside E7)
E12. Class "Deck"
E13. Operation "insert" (inside E12)
E14. Operation "pull" (inside E12)
E15. Class "Trick"
E16. Operation "next" (inside E15)
E17. Operation "getValue" (inside E15)
E18. Operation "getWinner" (inside E15)
E19. Operation "print" (inside E15)
E20. Operation "toString" (inside E15)
E21. Class "Play"
E22. Operation "next" (inside E21)
E23. Class "Game"
E24. Operation "isOver" (inside E23)
E25. Operation "getWinner" (inside E23)
E26. Class "GameNbPlay"
E27. Class "GameMaxPoints"
E28. Class "humanPlayer"
E29. Class "automataPlayer"

Relationships:
R1. Generalization from E26 to E23
R2. Generalization from E27 to E23
R3. Generalization from E28 to E1
R4. Association from E1 to E23
R5. Association with aggregation=composite from E21 to E23
R6. Association with aggregation=composite from E15 to E21
R7. Association from E12 to E21
R8. Generalization from E29 to E1
R9. Association from E2 to E1
R10. Association with aggregation=shared from E6 to E2
R11. Association with aggregation=shared from E6 to E12
