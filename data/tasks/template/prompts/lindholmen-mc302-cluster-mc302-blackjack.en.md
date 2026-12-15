Draw the following UML diagram in UML XMI. It has 43 elements and 8 relationships.
Title: blackjack

Elements:
E1. Interface "IDeck"
E2. Operation "draw" (inside E1)
E3. Operation "cardsLeft" (inside E1)
E4. Operation "shuffle" (inside E1)
E5. Operation "reshuffle" (inside E1)
E6. Operation "cut" (inside E1)
E7. Operation "cut" (inside E1)
E8. Interface "ICard"
E9. Operation "getValue" (inside E8)
E10. Operation "getValues" (inside E8)
E11. Operation "equals" (inside E8)
E12. Operation "resetOwner" (inside E8)
E13. Operation "resetOwner" (inside E8)
E14. Interface "IPlayer"
E15. Operation "addCard" (inside E14)
E16. Operation "showHand" (inside E14)
E17. Operation "showHand" (inside E14)
E18. Operation "howManyCards" (inside E14)
E19. Interface "IManager"
E20. Operation "connect" (inside E19)
E21. Operation "initializeStandartComponents" (inside E19)
E22. Operation "drawCardForPlayer" (inside E19)
E23. Operation "putCardOnTable" (inside E19)
E24. Operation "getPlayerInformation" (inside E19)
E25. Operation "endGame" (inside E19)
E26. Interface "IGame"
E27. Operation "canFinish" (inside E26)
E28. Operation "finish" (inside E26)
E29. Operation "run" (inside E26)
E30. Interface "ITable"
E31. Operation "getStacks" (inside E30)
E32. Operation "getAllStacks" (inside E30)
E33. Operation "newStack" (inside E30)
E34. Operation "addToStack" (inside E30)
E35. Operation "addToStack" (inside E30)
E36. Operation "cleanTable" (inside E30)
E37. Interface "ICardStack"
E38. Operation "getName" (inside E37)
E39. Operation "getId" (inside E37)
E40. Operation "isPlayerAllowed" (inside E37)
E41. Operation "getCards" (inside E37)
E42. Class "List"
E43. Class "Vector"

Relationships:
R1. Dependency from E1 to E8
R2. Dependency from E30 to E8
R3. Dependency from E30 to E37
R4. Dependency from E19 to E30
R5. Dependency from E19 to E1
R6. Dependency from E19 to E8
R7. Dependency from E26 to E19
R8. Dependency from E19 to E14
