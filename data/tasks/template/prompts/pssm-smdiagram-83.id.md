Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 14 elemen dan 11 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Junction006_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. Pseudostate dengan kind=junction "Junction1" (di dalam E5)
E7. State "S1.2" (di dalam E5)
E8. State "S1.3" (di dalam E5)
E9. Pseudostate dengan kind=junction "Junction2" (di dalam E5)
E10. FinalState "FinalState1" (di dalam E5)
E11. Pseudostate dengan kind=entryPoint "EntryPoint1" (di dalam E4)
E12. Pseudostate dengan kind=exitPoint "ExitPoint1" (di dalam E4)
E13. State "wait" (di dalam E2)
E14. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E13 "T1"
R2. Transition dari E13 ke E11 "T2"
R3. Transition dari E11 ke E6 "T1.1"
R4. Transition dari E6 ke E7 "T1.2"
R5. Transition dari E6 ke E8 "T1.3"
R6. Transition dari E8 ke E9 "T1.5"
R7. Transition dari E9 ke E12 "T1.7"
R8. Transition dari E7 ke E10 "T1.4"
R9. Transition dari E9 ke E10 "T1.6"
R10. Transition dari E12 ke E14 "T3"
R11. Transition dari E4 ke E14 "T4"
