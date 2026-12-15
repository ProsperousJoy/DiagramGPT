Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 9 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Entry002_Test_B$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S2.1" (di dalam E6)
E9. Activity "entry" (di dalam E8)
E10. FinalState "FSR2" (di dalam E6)
E11. Region "Region2" (di dalam E5)
E12. Pseudostate dengan kind=initial "Initial1" (di dalam E11)
E13. State "S1.1" (di dalam E11)
E14. Activity "entry" (di dalam E13)
E15. State "S1.2" (di dalam E11)
E16. Activity "entry" (di dalam E15)
E17. FinalState "FSR1" (di dalam E11)
E18. Pseudostate dengan kind=entryPoint "EntryPoint1" (di dalam E5)
E19. FinalState "FS1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E18 "T2"
R3. Transition dari E5 ke E19 "T3"
R4. Transition dari E12 ke E13
R5. Transition dari E13 ke E15 "T1.1"
R6. Transition dari E18 ke E15 "T1.2"
R7. Transition dari E7 ke E8 "T2.1"
R8. Transition dari E15 ke E17 "T1.3"
R9. Transition dari E8 ke E10 "T2.2"
