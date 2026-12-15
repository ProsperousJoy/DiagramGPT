Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 12 elemen dan 8 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Exit003_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Pseudostate dengan kind=exitPoint "ExitPoint1" (di dalam E5)
E10. Activity "exit" (di dalam E5)
E11. FinalState "FS1" (di dalam E2)
E12. State "S3" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E8 ke E9 "T1.2"
R5. Transition dari E9 ke E12 "T3"
R6. Transition dari E9 ke E12 "T4"
R7. Transition dari E12 ke E11 "T6"
R8. Transition dari E9 ke E12 "T5"
