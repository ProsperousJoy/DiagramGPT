Draw the following UML diagram in UML XMI. It has 27 elements and 8 relationships.
Title: NewDiagram

Elements:
E1. Interface "Player"
E2. Operation "getName" (inside E1)
E3. Interface "Deck"
E4. Operation "drawCard" (inside E3)
E5. Operation "shuffle" (inside E3)
E6. Interface "Team"
E7. Operation "getPlayers" (inside E6)
E8. Interface "PointHolder"
E9. Operation "getPoints" (inside E8)
E10. Operation "setPoints" (inside E8)
E11. Interface "Croupier"
E12. Interface "Card"
E13. Operation "getNumber" (inside E12)
E14. Operation "getSuit" (inside E12)
E15. Interface "CardHolder"
E16. Operation "addCard" (inside E15)
E17. Operation "discardCard" (inside E15)
E18. Operation "getHand" (inside E15)
E19. Operation "cleanHand" (inside E15)
E20. Interface "Table"
E21. Operation "getWinningCard" (inside E20)
E22. Operation "GetWinningTeam" (inside E20)
E23. Operation "playCard" (inside E20)
E24. Operation "getAllCards" (inside E20)
E25. Operation "cleanTable" (inside E20)
E26. Class "CardNumber"
E27. Class "Suit"

Relationships:
R1. Association from E6 to E1
R2. Association from E3 to E12
R3. Generalization from E8 to E6
R4. Generalization from E8 to E1
R5. Generalization from E15 to E1
R6. Association from E11 to E20
R7. Association from E11 to E1
R8. Association from E11 to E3
