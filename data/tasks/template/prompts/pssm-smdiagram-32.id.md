Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 8 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Fork002_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=fork "Fork1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Region "Region1" (di dalam E8)
E10. State "S1.1.1" (di dalam E9)
E11. FinalState "FinalState1" (di dalam E9)
E12. Region "Region2" (di dalam E8)
E13. State "S1.2.1" (di dalam E12)
E14. FinalState "FinalState1" (di dalam E12)
E15. Activity "entry" (di dalam E8)
E16. FinalState "FinalState1" (di dalam E6)
E17. Activity "entry" (di dalam E5)
E18. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E7 "T2"
R3. Transition dari E7 ke E10 "T2.1"
R4. Transition dari E7 ke E13 "T2.2"
R5. Transition dari E13 ke E14 "T2.4"
R6. Transition dari E10 ke E11 "T2.3"
R7. Transition dari E8 ke E16 "T2.5"
R8. Transition dari E5 ke E18 "T3"
