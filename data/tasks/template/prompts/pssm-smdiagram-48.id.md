Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 8 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Deferred003_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. State "S1.1" (di dalam E6)
E8. Region "Region1" (di dalam E7)
E9. State "S1.1.1" (di dalam E8)
E10. Activity "exit" (di dalam E9)
E11. Pseudostate dengan kind=initial "Initial1" (di dalam E8)
E12. FinalState "FinalState1" (di dalam E8)
E13. Activity "exit" (di dalam E7)
E14. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E15. State "S1.2" (di dalam E6)
E16. Activity "exit" (di dalam E15)
E17. FinalState "FinalState1" (di dalam E6)
E18. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E14 ke E7 "T1.1"
R4. Transition dari E11 ke E9 "T1.1.1"
R5. Transition dari E9 ke E12 "T1.1.2"
R6. Transition dari E5 ke E18 "T3"
R7. Transition dari E7 ke E15 "T1.2"
R8. Transition dari E15 ke E17 "T1.3"
