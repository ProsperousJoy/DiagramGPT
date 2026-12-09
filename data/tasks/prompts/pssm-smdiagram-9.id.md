Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 12 elemen dan 4 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Entering004_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. State "S1.1" (di dalam E5)
E7. Activity "entry" (di dalam E6)
E8. FinalState "FinalState1" (di dalam E5)
E9. Activity "entry" (di dalam E4)
E10. Activity "exit" (di dalam E4)
E11. FinalState "FinalState1" (di dalam E2)
E12. State "waiting" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E12 "T1"
R2. Transition dari E6 ke E8 "T1.1"
R3. Transition dari E4 ke E11 "T3"
R4. Transition dari E12 ke E4 "T2"
