Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 9 elemen dan 5 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Behavior003_Test_A$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Activity "doActivity" (di dalam E5)
E7. Activity "entry" (di dalam E5)
E8. FinalState "FS1" (di dalam E2)
E9. State "error" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E9 ke E8 "T4"
R4. Transition dari E5 ke E9 "T3"
R5. Transition dari E5 ke E8 "T5"
