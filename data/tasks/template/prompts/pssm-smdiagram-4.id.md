Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 17 elemen dan 7 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Entering011_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "waiting" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.2" (di dalam E6)
E9. Activity "entry" (di dalam E8)
E10. FinalState "FinalState1" (di dalam E6)
E11. Region "Region2" (di dalam E5)
E12. Pseudostate dengan kind=initial "Initial1" (di dalam E11)
E13. State "S1.1" (di dalam E11)
E14. Activity "entry" (di dalam E13)
E15. FinalState "FinalState1" (di dalam E11)
E16. Activity "entry" (di dalam E5)
E17. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E12 ke E13 "T1.1"
R4. Transition dari E13 ke E15 "T1.2"
R5. Transition dari E8 ke E10 "T2.2"
R6. Transition dari E7 ke E8 "T2.1"
R7. Transition dari E5 ke E17 "T3"
