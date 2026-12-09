Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 21 elemen dan 29 hubungan.
Judul: DVD Player

Elemen:
E1. StateMachine "StateMachine1"
E2. Region "Region1" (di dalam E1)
E3. State (tanpa label) (di dalam E2)
E4. Activity "LED einschalten" (di dalam E3)
E5. FinalState "Aus" (di dalam E2)
E6. State "An" (di dalam E2)
E7. Region "Region1" (di dalam E6)
E8. Pseudostate dengan kind=initial (tanpa label) (di dalam E7)
E9. State "Titelmenue" (di dalam E7)
E10. Activity "Clip anzeigen" (di dalam E9)
E11. State "Abspielen" (di dalam E7)
E12. Activity "Abspielen stoppen" (di dalam E11)
E13. State "Pausiert" (di dalam E7)
E14. State "Sprachauswahl" (di dalam E7)
E15. State "Extras" (di dalam E7)
E16. State "Szenenauswahl" (di dalam E7)
E17. State "Menue" (di dalam E7)
E18. Activity "Menue anzeigen" (di dalam E17)
E19. State "Bestaetigt" (di dalam E7)
E20. Pseudostate dengan kind=initial (tanpa label) (di dalam E2)
E21. State "A" (di dalam E2)

Hubungan:
R1. Transition dari E20 ke E3
R2. Transition dari E3 ke E6
R3. Transition dari E8 ke E9
R4. Transition dari E15 ke E19
R5. Transition dari E11 ke E17
R6. Transition dari E14 ke E19
R7. Transition dari E9 ke E14
R8. Transition dari E9 ke E16
R9. Transition dari E11 ke E13
R10. Transition dari E16 ke E19
R11. Transition dari E9 ke E15
R12. Transition dari E19 ke E11
R13. Transition dari E17 ke E19
R14. Transition dari E9 ke E3
R15. Transition dari E14 ke E3
R16. Transition dari E16 ke E3
R17. Transition dari E13 ke E3
R18. Transition dari E11 ke E3
R19. Transition dari E17 ke E3
R20. Transition dari E19 ke E3
R21. Transition dari E15 ke E3
R22. Transition dari E3 ke E5
R23. Transition dari E11 ke E9
R24. Transition dari E16 ke E9
R25. Transition dari E14 ke E9
R26. Transition dari E15 ke E9
R27. Transition dari E11 ke E9
R28. Transition dari E9 ke E11
R29. Transition dari E13 ke E11
