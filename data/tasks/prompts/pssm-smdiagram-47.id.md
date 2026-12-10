Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 7 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Deferred002_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Activity "exit" (di dalam E5)
E7. State "S2" (di dalam E2)
E8. Activity "entry" (di dalam E7)
E9. State "S3" (di dalam E2)
E10. Activity "entry" (di dalam E9)
E11. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E5 ke E7 "T3"
R4. Transition dari E5 ke E7 "T4"
R5. Transition dari E7 ke E9 "T5"
R6. Transition dari E7 ke E9 "T6"
R7. Transition dari E9 ke E11 "T7"
