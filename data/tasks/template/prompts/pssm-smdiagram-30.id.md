Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 7 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Join001_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. State "S2.1" (di dalam E6)
E8. Activity "exit" (di dalam E7)
E9. Region "Region2" (di dalam E5)
E10. State "S1.1" (di dalam E9)
E11. Activity "exit" (di dalam E10)
E12. Activity "exit" (di dalam E5)
E13. Pseudostate dengan kind=fork "Fork1" (di dalam E2)
E14. Pseudostate dengan kind=join "Join1" (di dalam E2)
E15. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E13 "T2"
R3. Transition dari E13 ke E10 "T2.1"
R4. Transition dari E13 ke E7 "T2.2"
R5. Transition dari E10 ke E14 "T2.3"
R6. Transition dari E7 ke E14 "T2.4"
R7. Transition dari E14 ke E15 "T3"
