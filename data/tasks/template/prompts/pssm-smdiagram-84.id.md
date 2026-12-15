Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 16 elemen dan 6 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "History002_Test_C$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Activity "entry" (di dalam E8)
E10. State "S1.2" (di dalam E6)
E11. Activity "entry" (di dalam E10)
E12. Pseudostate dengan kind=shallowHistory "ShallowHistory1" (di dalam E6)
E13. FinalState "FinalState1" (di dalam E6)
E14. Activity "entry" (di dalam E5)
E15. Activity "exit" (di dalam E5)
E16. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E12 "T2"
R3. Transition dari E5 ke E16 "T3"
R4. Transition dari E7 ke E8 "T1.1"
R5. Transition dari E8 ke E10 "T1.2"
R6. Transition dari E10 ke E13 "T1.3"
