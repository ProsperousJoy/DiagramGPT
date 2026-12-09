Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 20 elemen dan 8 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Transition011_Test_D$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Activity "entry" (di dalam E8)
E10. Activity "exit" (di dalam E8)
E11. FinalState "FinalState1" (di dalam E6)
E12. Region "Region2" (di dalam E5)
E13. Pseudostate dengan kind=initial "Initial1" (di dalam E12)
E14. State "S2.1" (di dalam E12)
E15. Activity "entry" (di dalam E14)
E16. Activity "exit" (di dalam E14)
E17. FinalState "FinalState1" (di dalam E12)
E18. Pseudostate dengan kind=exitPoint "ExitPoint1" (di dalam E5)
E19. Activity "exit" (di dalam E5)
E20. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E5 ke E18 "T3"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E8 ke E11 "T1.2"
R5. Transition dari E13 ke E14 "T2.1"
R6. Transition dari E14 ke E17 "T2.2"
R7. Transition dari E4 ke E5 "T2"
R8. Transition dari E18 ke E20 "T4"
