Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 8 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Join002_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. State "S1.1" (di dalam E6)
E8. Region "Region1" (di dalam E7)
E9. Pseudostate dengan kind=initial "Initial1" (di dalam E8)
E10. State "S1.2.1" (di dalam E8)
E11. Region "Region2" (di dalam E7)
E12. Pseudostate dengan kind=initial "Initial1" (di dalam E11)
E13. State "S1.1.1" (di dalam E11)
E14. Pseudostate dengan kind=join "Join1" (di dalam E6)
E15. Activity "exit" (di dalam E5)
E16. FinalState "FinalState1" (di dalam E2)
E17. State "S2" (di dalam E2)
E18. Activity "entry" (di dalam E17)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E7 "T2"
R3. Transition dari E12 ke E13 "T1.1"
R4. Transition dari E9 ke E10 "T2.1"
R5. Transition dari E13 ke E14 "T1.2"
R6. Transition dari E10 ke E14 "T2.2"
R7. Transition dari E14 ke E17 "T3"
R8. Transition dari E17 ke E16 "T4"
