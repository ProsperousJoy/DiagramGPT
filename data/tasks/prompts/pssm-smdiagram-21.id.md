Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 8 elemen dan 5 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Choice001_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "Increment" (di dalam E2)
E5. Activity "increment" (di dalam E4)
E6. State "wait" (di dalam E2)
E7. Pseudostate dengan kind=choice "Choice1" (di dalam E2)
E8. FinalState "FS1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E6 "T1"
R2. Transition dari E6 ke E4 "T2"
R3. Transition dari E4 ke E7 "T3"
R4. Transition dari E7 ke E8 "T5"
R5. Transition dari E7 ke E4 "T4"
