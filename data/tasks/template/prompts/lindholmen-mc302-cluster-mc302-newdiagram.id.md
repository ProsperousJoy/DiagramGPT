Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 27 elemen dan 8 hubungan.
Judul: NewDiagram

Elemen:
E1. Interface "Player"
E2. Operation "getName" (di dalam E1)
E3. Interface "Deck"
E4. Operation "drawCard" (di dalam E3)
E5. Operation "shuffle" (di dalam E3)
E6. Interface "Team"
E7. Operation "getPlayers" (di dalam E6)
E8. Interface "PointHolder"
E9. Operation "getPoints" (di dalam E8)
E10. Operation "setPoints" (di dalam E8)
E11. Interface "Croupier"
E12. Interface "Card"
E13. Operation "getNumber" (di dalam E12)
E14. Operation "getSuit" (di dalam E12)
E15. Interface "CardHolder"
E16. Operation "addCard" (di dalam E15)
E17. Operation "discardCard" (di dalam E15)
E18. Operation "getHand" (di dalam E15)
E19. Operation "cleanHand" (di dalam E15)
E20. Interface "Table"
E21. Operation "getWinningCard" (di dalam E20)
E22. Operation "GetWinningTeam" (di dalam E20)
E23. Operation "playCard" (di dalam E20)
E24. Operation "getAllCards" (di dalam E20)
E25. Operation "cleanTable" (di dalam E20)
E26. Class "CardNumber"
E27. Class "Suit"

Hubungan:
R1. Association dari E6 ke E1
R2. Association dari E3 ke E12
R3. Generalization dari E8 ke E6
R4. Generalization dari E8 ke E1
R5. Generalization dari E15 ke E1
R6. Association dari E11 ke E20
R7. Association dari E11 ke E1
R8. Association dari E11 ke E3
