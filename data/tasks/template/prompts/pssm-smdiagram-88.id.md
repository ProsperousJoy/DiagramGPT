Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 14 elemen dan 9 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Join003_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Region "Region2" (di dalam E5)
E10. Pseudostate dengan kind=initial "Initial1" (di dalam E9)
E11. State "S1.2" (di dalam E9)
E12. Pseudostate dengan kind=join "Join1" (di dalam E2)
E13. State "S2" (di dalam E2)
E14. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E10 ke E11 "T1.3"
R5. Transition dari E8 ke E12 "T1.2"
R6. Transition dari E11 ke E12 "T1.4"
R7. Transition dari E12 ke E13 "T3"
R8. Transition dari E12 ke E13 "T4"
R9. Transition dari E13 ke E14 "T5"
