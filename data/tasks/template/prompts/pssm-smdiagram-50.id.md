Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 8 elemen dan 5 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Behavior003_C_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. StateMachine "doActivity" (di dalam E5)
E7. FinalState "FinalState1" (di dalam E2)
E8. State "error" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E5 ke E7 "T3"
R4. Transition dari E8 ke E7 "T5"
R5. Transition dari E5 ke E8 "T4"
