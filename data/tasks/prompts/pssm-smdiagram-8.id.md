Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 17 elemen dan 7 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Exit001_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. State "S1.1" (di dalam E5)
E7. Region "Region1" (di dalam E6)
E8. Pseudostate dengan kind=initial "Initial1" (di dalam E7)
E9. State "S1.1.1" (di dalam E7)
E10. Activity "exit" (di dalam E9)
E11. Activity "exit" (di dalam E6)
E12. Pseudostate dengan kind=initial "Initial1" (di dalam E5)
E13. Activity "exit" (di dalam E4)
E14. Pseudostate dengan kind=exitPoint "ExitPoint1" (di dalam E4)
E15. State "S2" (di dalam E2)
E16. FinalState "FinalState1" (di dalam E2)
E17. State "wait" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E17 "T1"
R2. Transition dari E12 ke E6 "T1.1"
R3. Transition dari E8 ke E9 "T1.1.1"
R4. Transition dari E9 ke E14 "T1.2"
R5. Transition dari E15 ke E16 "T4"
R6. Transition dari E14 ke E15 "T3"
R7. Transition dari E17 ke E4 "T2"
