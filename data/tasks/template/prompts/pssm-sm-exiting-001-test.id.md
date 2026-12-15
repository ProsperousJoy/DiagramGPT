Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 6 hubungan.
Judul: SM_Exiting_001_Test

Elemen:
E1. StateMachine "Exiting001_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "waiting" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Region "Region1" (di dalam E8)
E10. Pseudostate dengan kind=initial "Initial1" (di dalam E9)
E11. State "S1.1.1" (di dalam E9)
E12. Activity "exit" (di dalam E11)
E13. Activity "exit" (di dalam E8)
E14. Region "Region2" (di dalam E5)
E15. Pseudostate dengan kind=initial "Initial1" (di dalam E14)
E16. State "S2.1" (di dalam E14)
E17. Activity "exit" (di dalam E16)
E18. Activity "exit" (di dalam E5)
E19. FinalState "FS1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E5 ke E19 "T3"
R4. Transition dari E7 ke E8 "T1.1"
R5. Transition dari E10 ke E11 "T1.1.1"
R6. Transition dari E15 ke E16
