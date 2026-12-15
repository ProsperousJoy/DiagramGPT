Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 43 elemen dan 8 hubungan.
Judul: blackjack

Elemen:
E1. Interface "IDeck"
E2. Operation "draw" (di dalam E1)
E3. Operation "cardsLeft" (di dalam E1)
E4. Operation "shuffle" (di dalam E1)
E5. Operation "reshuffle" (di dalam E1)
E6. Operation "cut" (di dalam E1)
E7. Operation "cut" (di dalam E1)
E8. Interface "ICard"
E9. Operation "getValue" (di dalam E8)
E10. Operation "getValues" (di dalam E8)
E11. Operation "equals" (di dalam E8)
E12. Operation "resetOwner" (di dalam E8)
E13. Operation "resetOwner" (di dalam E8)
E14. Interface "IPlayer"
E15. Operation "addCard" (di dalam E14)
E16. Operation "showHand" (di dalam E14)
E17. Operation "showHand" (di dalam E14)
E18. Operation "howManyCards" (di dalam E14)
E19. Interface "IManager"
E20. Operation "connect" (di dalam E19)
E21. Operation "initializeStandartComponents" (di dalam E19)
E22. Operation "drawCardForPlayer" (di dalam E19)
E23. Operation "putCardOnTable" (di dalam E19)
E24. Operation "getPlayerInformation" (di dalam E19)
E25. Operation "endGame" (di dalam E19)
E26. Interface "IGame"
E27. Operation "canFinish" (di dalam E26)
E28. Operation "finish" (di dalam E26)
E29. Operation "run" (di dalam E26)
E30. Interface "ITable"
E31. Operation "getStacks" (di dalam E30)
E32. Operation "getAllStacks" (di dalam E30)
E33. Operation "newStack" (di dalam E30)
E34. Operation "addToStack" (di dalam E30)
E35. Operation "addToStack" (di dalam E30)
E36. Operation "cleanTable" (di dalam E30)
E37. Interface "ICardStack"
E38. Operation "getName" (di dalam E37)
E39. Operation "getId" (di dalam E37)
E40. Operation "isPlayerAllowed" (di dalam E37)
E41. Operation "getCards" (di dalam E37)
E42. Class "List"
E43. Class "Vector"

Hubungan:
R1. Dependency dari E1 ke E8
R2. Dependency dari E30 ke E8
R3. Dependency dari E30 ke E37
R4. Dependency dari E19 ke E30
R5. Dependency dari E19 ke E1
R6. Dependency dari E19 ke E8
R7. Dependency dari E26 ke E19
R8. Dependency dari E19 ke E14
