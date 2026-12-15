Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 9 elemen dan 3 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Transition010$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "Waiting" (di dalam E2)
E5. Activity "exit" (di dalam E4)
E6. State "S1" (di dalam E2)
E7. Activity "entry" (di dalam E6)
E8. Activity "exit" (di dalam E6)
E9. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4
R2. Transition dari E4 ke E6 "T1"
R3. Transition dari E6 ke E9 "T2"
