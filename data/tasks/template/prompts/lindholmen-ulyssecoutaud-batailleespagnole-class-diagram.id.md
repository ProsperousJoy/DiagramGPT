Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 29 elemen dan 11 hubungan.
Judul: Class Diagram

Elemen:
E1. Class "Player"
E2. Class "Hand"
E3. Operation "print" (di dalam E2)
E4. Operation "putCard" (di dalam E2)
E5. Operation "takeCard" (di dalam E2)
E6. Class "Card"
E7. Enumeration "Color"
E8. EnumerationLiteral "Or" (di dalam E7)
E9. EnumerationLiteral "Epée" (di dalam E7)
E10. EnumerationLiteral "Coupe" (di dalam E7)
E11. EnumerationLiteral "Baton" (di dalam E7)
E12. Class "Deck"
E13. Operation "insert" (di dalam E12)
E14. Operation "pull" (di dalam E12)
E15. Class "Trick"
E16. Operation "next" (di dalam E15)
E17. Operation "getValue" (di dalam E15)
E18. Operation "getWinner" (di dalam E15)
E19. Operation "print" (di dalam E15)
E20. Operation "toString" (di dalam E15)
E21. Class "Play"
E22. Operation "next" (di dalam E21)
E23. Class "Game"
E24. Operation "isOver" (di dalam E23)
E25. Operation "getWinner" (di dalam E23)
E26. Class "GameNbPlay"
E27. Class "GameMaxPoints"
E28. Class "humanPlayer"
E29. Class "automataPlayer"

Hubungan:
R1. Generalization dari E26 ke E23
R2. Generalization dari E27 ke E23
R3. Generalization dari E28 ke E1
R4. Association dari E1 ke E23
R5. Association dengan aggregation=composite dari E21 ke E23
R6. Association dengan aggregation=composite dari E15 ke E21
R7. Association dari E12 ke E21
R8. Generalization dari E29 ke E1
R9. Association dari E2 ke E1
R10. Association dengan aggregation=shared dari E6 ke E2
R11. Association dengan aggregation=shared dari E6 ke E12
