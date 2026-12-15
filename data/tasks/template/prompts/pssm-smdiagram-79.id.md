Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 10 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Junction002_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. Pseudostate dengan kind=junction "Junction1" (di dalam E6)
E9. State "S1.1" (di dalam E6)
E10. State "S1.2" (di dalam E6)
E11. FinalState "FinalState1" (di dalam E6)
E12. Activity "entry" (di dalam E5)
E13. Activity "exit" (di dalam E5)
E14. FinalState "FinalState1" (di dalam E2)
E15. State "S2" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E8 ke E9 "T1.2"
R5. Transition dari E8 ke E10 "T1.3"
R6. Transition dari E10 ke E11 "T1.5"
R7. Transition dari E9 ke E11 "T1.4"
R8. Transition dari E5 ke E14 "T5"
R9. Transition dari E4 ke E15 "T3"
R10. Transition dari E15 ke E14 "T4"
