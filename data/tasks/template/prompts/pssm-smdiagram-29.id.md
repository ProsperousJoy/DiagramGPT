Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 21 elemen dan 11 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Fork001_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. State "S1.2" (di dalam E6)
E8. Activity "entry" (di dalam E7)
E9. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E10. Region "Region2" (di dalam E5)
E11. State "S1.1" (di dalam E10)
E12. Activity "entry" (di dalam E11)
E13. Pseudostate dengan kind=initial "Initial1" (di dalam E10)
E14. Region "Region3" (di dalam E5)
E15. Pseudostate dengan kind=initial "Initial1" (di dalam E14)
E16. State "S1.3" (di dalam E14)
E17. Activity "entry" (di dalam E16)
E18. Pseudostate dengan kind=exitPoint "ExitPoint1" (di dalam E5)
E19. Activity "entry" (di dalam E5)
E20. Pseudostate dengan kind=fork "Fork1" (di dalam E2)
E21. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E20 "T2"
R3. Transition dari E20 ke E11 "T3"
R4. Transition dari E13 ke E11 "T1.1"
R5. Transition dari E11 ke E18 "T1.2"
R6. Transition dari E20 ke E7 "T4"
R7. Transition dari E7 ke E18 "T2.2"
R8. Transition dari E9 ke E7 "T2.1"
R9. Transition dari E18 ke E21 "T5"
R10. Transition dari E15 ke E16 "T3.1"
R11. Transition dari E16 ke E18 "T3.2"
