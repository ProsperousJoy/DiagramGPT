Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 6 hubungan.
Judul: Event_016_Test_SM

Elemen:
E1. StateMachine "Event016_Test_A$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. Pseudostate dengan kind=initial "Initial1" (di dalam E5)
E7. State "S1.1" (di dalam E5)
E8. FinalState "FS1.1" (di dalam E5)
E9. State "S2" (di dalam E2)
E10. FinalState "FS1" (di dalam E2)
E11. State "wait" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E11 "T1"
R2. Transition dari E6 ke E7 "T1.1"
R3. Transition dari E7 ke E8 "T1.2"
R4. Transition dari E4 ke E9 "T3"
R5. Transition dari E9 ke E10 "T4"
R6. Transition dari E11 ke E4 "T2"
