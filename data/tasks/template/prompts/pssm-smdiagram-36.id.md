Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 7 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Transition011_Test_A$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. State "S1.1" (di dalam E6)
E8. Activity "entry" (di dalam E7)
E9. Activity "exit" (di dalam E7)
E10. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E11. State "S1.2" (di dalam E6)
E12. Activity "entry" (di dalam E11)
E13. FinalState "FinalState1" (di dalam E6)
E14. Activity "exit" (di dalam E5)
E15. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E10 ke E7 "T1.1"
R4. Transition dari E5 ke E15 "T3"
R5. Transition dari E7 ke E11 "T1.2"
R6. Transition dari E5 ke E11 "T1.3"
R7. Transition dari E11 ke E13 "T1.4"
