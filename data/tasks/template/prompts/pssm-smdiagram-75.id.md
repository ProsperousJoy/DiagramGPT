Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 23 elemen dan 10 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "History002_Test_A$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Activity "exit" (di dalam E8)
E10. State "S1.2" (di dalam E6)
E11. Region "Region1" (di dalam E10)
E12. Pseudostate dengan kind=initial "Initial1" (di dalam E11)
E13. State "S1.2.1" (di dalam E11)
E14. Activity "exit" (di dalam E13)
E15. State "S1.2.2" (di dalam E11)
E16. Activity "entry" (di dalam E15)
E17. FinalState "FinalState1" (di dalam E11)
E18. Activity "entry" (di dalam E10)
E19. FinalState "FinalState1" (di dalam E6)
E20. Pseudostate dengan kind=shallowHistory "ShallowHistory1" (di dalam E6)
E21. Activity "entry" (di dalam E5)
E22. Activity "exit" (di dalam E5)
E23. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E8 ke E10 "T1.2"
R5. Transition dari E12 ke E13 "T1.2.1"
R6. Transition dari E13 ke E15 "T1.2.2"
R7. Transition dari E15 ke E17 "T1.2.3"
R8. Transition dari E10 ke E19 "T1.3"
R9. Transition dari E5 ke E20 "T3"
R10. Transition dari E5 ke E23 "T4"
