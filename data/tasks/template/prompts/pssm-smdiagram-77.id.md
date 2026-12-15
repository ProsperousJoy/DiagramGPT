Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 30 elemen dan 13 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "History002_Test_B$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Activity "exit" (di dalam E8)
E10. State "S1.2" (di dalam E6)
E11. Activity "entry" (di dalam E10)
E12. FinalState "FinalState1" (di dalam E6)
E13. Region "Region2" (di dalam E5)
E14. Pseudostate dengan kind=initial "Initial1" (di dalam E13)
E15. Pseudostate dengan kind=shallowHistory "ShallowHistory1" (di dalam E13)
E16. State "S2.1" (di dalam E13)
E17. Activity "exit" (di dalam E16)
E18. State "S2.2" (di dalam E13)
E19. Region "Region1" (di dalam E18)
E20. Pseudostate dengan kind=initial "Initial1" (di dalam E19)
E21. State "S2.2.1" (di dalam E19)
E22. Activity "exit" (di dalam E21)
E23. State "S2.2.2" (di dalam E19)
E24. Activity "entry" (di dalam E23)
E25. FinalState "FinalState1" (di dalam E19)
E26. Activity "entry" (di dalam E18)
E27. FinalState "FinalState1" (di dalam E13)
E28. Activity "entry" (di dalam E5)
E29. Activity "exit" (di dalam E5)
E30. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E8 ke E10 "T1.2"
R5. Transition dari E10 ke E12 "T1.3"
R6. Transition dari E5 ke E30 "T4"
R7. Transition dari E5 ke E15 "T3"
R8. Transition dari E14 ke E16 "T2.1"
R9. Transition dari E18 ke E27 "T2.3"
R10. Transition dari E16 ke E18 "T2.2"
R11. Transition dari E20 ke E21 "T2.2.1"
R12. Transition dari E21 ke E23 "T2.2.2"
R13. Transition dari E23 ke E25 "T2.2.3"
