Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 9 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Entry002_Test_E$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. State "S1.1" (di dalam E6)
E8. Activity "entry" (di dalam E7)
E9. FinalState "FSR1" (di dalam E6)
E10. Region "Region2" (di dalam E5)
E11. State "S2.1" (di dalam E10)
E12. Activity "entry" (di dalam E11)
E13. FinalState "FSR2" (di dalam E10)
E14. Pseudostate dengan kind=entryPoint "EntryPoint1" (di dalam E5)
E15. Activity "entry" (di dalam E5)
E16. FinalState "FS1" (di dalam E2)
E17. State "S2" (di dalam E2)
E18. Activity "entry" (di dalam E17)
E19. Activity "exit" (di dalam E17)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E14 "T2"
R3. Transition dari E14 ke E7 "T1.1"
R4. Transition dari E14 ke E11 "T2.1"
R5. Transition dari E7 ke E9 "T1.2"
R6. Transition dari E11 ke E13 "T2.2"
R7. Transition dari E5 ke E16 "T3"
R8. Transition dari E4 ke E17 "T4"
R9. Transition dari E17 ke E16 "T5"
