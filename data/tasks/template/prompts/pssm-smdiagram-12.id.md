Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 21 elemen dan 7 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Event018_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. State "S1.1" (di dalam E5)
E7. Region "Region1" (di dalam E6)
E8. State "S1.1.1" (di dalam E7)
E9. Activity "exit" (di dalam E8)
E10. Pseudostate dengan kind=initial "Initial1" (di dalam E7)
E11. Activity "exit" (di dalam E6)
E12. Pseudostate dengan kind=initial "Initial1" (di dalam E5)
E13. Activity "exit" (di dalam E4)
E14. State "wait" (di dalam E2)
E15. State "S2" (di dalam E2)
E16. Region "Region1" (di dalam E15)
E17. State "S1.2" (di dalam E16)
E18. Activity "entry" (di dalam E17)
E19. FinalState "FS1.2" (di dalam E16)
E20. Activity "entry" (di dalam E15)
E21. FinalState "FS1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E14 "T1"
R2. Transition dari E12 ke E6 "T1.1"
R3. Transition dari E14 ke E4 "T2"
R4. Transition dari E8 ke E17 "T3"
R5. Transition dari E17 ke E19 "T1.1"
R6. Transition dari E15 ke E21 "T4"
R7. Transition dari E10 ke E8 "T1.1.1"
