Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 29 elemen dan 13 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Transition023_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. State "S1.1" (di dalam E6)
E8. Activity "entry" (di dalam E7)
E9. Activity "exit" (di dalam E7)
E10. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E11. Pseudostate dengan kind=exitPoint "ExitPoint1" (di dalam E5)
E12. Pseudostate dengan kind=entryPoint "EntryPoint1" (di dalam E5)
E13. Activity "entry" (di dalam E5)
E14. Activity "exit" (di dalam E5)
E15. FinalState "FinalState1" (di dalam E2)
E16. State "S2" (di dalam E2)
E17. Region "Region1" (di dalam E16)
E18. Pseudostate dengan kind=junction "Junction1" (di dalam E17)
E19. State "S2.1" (di dalam E17)
E20. Activity "entry" (di dalam E19)
E21. FinalState "FinalState1" (di dalam E17)
E22. Region "Region2" (di dalam E16)
E23. State "S2.2" (di dalam E22)
E24. Activity "entry" (di dalam E23)
E25. FinalState "FinalState1" (di dalam E22)
E26. Activity "entry" (di dalam E16)
E27. Activity "exit" (di dalam E16)
E28. Pseudostate dengan kind=fork "Fork1" (di dalam E2)
E29. State "end" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E7 "T2"
R3. Transition dari E7 ke E11 "T1.2"
R4. Transition dari E11 ke E12 "T3"
R5. Transition dari E10 ke E7 "T1.1"
R6. Transition dari E7 ke E28 "T1.3"
R7. Transition dari E28 ke E23 "T5"
R8. Transition dari E28 ke E18 "T4"
R9. Transition dari E18 ke E19 "T2.2"
R10. Transition dari E19 ke E21 "T2.3"
R11. Transition dari E23 ke E25 "T2.4"
R12. Transition dari E18 ke E29 "T2.1"
R13. Transition dari E29 ke E15 "T6"
