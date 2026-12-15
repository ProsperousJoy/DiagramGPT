Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 6 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Event015_Test$behavior$1"
E2. Region "Region2" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "waiting" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. FinalState "FS1.2" (di dalam E6)
E10. FinalState "FSR1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E8 ke E9 "T1.2"
R5. Transition dari E8 ke E9 "T1.3"
R6. Transition dari E5 ke E10 "T3"
