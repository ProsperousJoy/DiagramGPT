Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 4 hubungan.
Judul: SM_Entering_009_Test

Elemen:
E1. StateMachine "Entering009_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. State "S1.1" (di dalam E5)
E7. Activity "entry" (di dalam E6)
E8. FinalState "FS1" (di dalam E5)
E9. Pseudostate dengan kind=entryPoint "EntryPoint1" (di dalam E4)
E10. Activity "entry" (di dalam E4)
E11. State "waiting" (di dalam E2)

Hubungan:
R1. Transition dari E11 ke E9 "T2"
R2. Transition dari E9 ke E6 "T1.1"
R3. Transition dari E6 ke E8 "T1.2"
R4. Transition dari E3 ke E11 "T1"
