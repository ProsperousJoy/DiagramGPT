Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 21 elemen dan 8 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Exiting003_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Region "Region1" (di dalam E8)
E10. Pseudostate dengan kind=initial "Initial1" (di dalam E9)
E11. State "S1.1.1" (di dalam E9)
E12. Activity "exit" (di dalam E11)
E13. FinalState "FSR1" (di dalam E9)
E14. Region "Region2" (di dalam E8)
E15. Pseudostate dengan kind=initial "Initial1" (di dalam E14)
E16. State "S1.2.1" (di dalam E14)
E17. Activity "exit" (di dalam E16)
E18. FinalState "FSR2" (di dalam E14)
E19. Activity "exit" (di dalam E8)
E20. Activity "exit" (di dalam E5)
E21. FinalState "FS1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E10 ke E11 "T1.1.1"
R5. Transition dari E15 ke E16 "T1.2.1"
R6. Transition dari E11 ke E13 "T1.1.2"
R7. Transition dari E16 ke E18 "T1.2.2"
R8. Transition dari E5 ke E21 "T3"
