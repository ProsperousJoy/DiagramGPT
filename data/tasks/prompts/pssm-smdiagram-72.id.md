Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 14 elemen dan 5 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Event017_Test_B$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1" (di dalam E6)
E9. Activity "entry" (di dalam E8)
E10. Activity "exit" (di dalam E8)
E11. Activity "doActivity" (di dalam E8)
E12. FinalState "FinalState1" (di dalam E6)
E13. Activity "entry" (di dalam E5)
E14. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E5 ke E14 "T3"
R4. Transition dari E7 ke E8 "T1.1"
R5. Transition dari E8 ke E12 "T1.2"
