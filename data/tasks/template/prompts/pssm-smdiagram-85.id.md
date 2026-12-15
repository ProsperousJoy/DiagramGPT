Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 8 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "History001_Test_D$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. Pseudostate dengan kind=deepHistory "DeepHistory1" (di dalam E2)
E6. State "S1" (di dalam E2)
E7. Region "Region1" (di dalam E6)
E8. Pseudostate dengan kind=initial "Initial1" (di dalam E7)
E9. State "S1.1" (di dalam E7)
E10. Activity "entry" (di dalam E9)
E11. State "S1.2" (di dalam E7)
E12. Activity "entry" (di dalam E11)
E13. FinalState "FinalState1" (di dalam E7)
E14. Activity "entry" (di dalam E6)
E15. Activity "exit" (di dalam E6)
E16. State "S2" (di dalam E2)
E17. Activity "entry" (di dalam E16)
E18. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E6 "T2"
R3. Transition dari E11 ke E5 "T3"
R4. Transition dari E6 ke E16 "T4"
R5. Transition dari E16 ke E18 "T5"
R6. Transition dari E8 ke E9 "T1.1"
R7. Transition dari E9 ke E11 "T1.2"
R8. Transition dari E11 ke E13 "T1.3"
