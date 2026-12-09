Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 12 elemen dan 5 hubungan.
Judul: SM_Exiting_004_Test

Elemen:
E1. StateMachine "Exiting004$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. Pseudostate dengan kind=initial "Initial1" (di dalam E5)
E7. State "S1.1" (di dalam E5)
E8. Activity "exit" (di dalam E7)
E9. Pseudostate dengan kind=exitPoint "ExitPoint1" (di dalam E4)
E10. Activity "exit" (di dalam E4)
E11. FinalState "FS1" (di dalam E2)
E12. State "waiting" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E12 "T1"
R2. Transition dari E6 ke E7 "T1.1"
R3. Transition dari E7 ke E9 "T1.2"
R4. Transition dari E9 ke E11 "T3"
R5. Transition dari E12 ke E4 "T2"
