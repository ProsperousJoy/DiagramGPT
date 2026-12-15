Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 16 elemen dan 6 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Transition011_Test_E$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Activity "exit" (di dalam E8)
E10. Activity "entry" (di dalam E8)
E11. FinalState "FinalState1" (di dalam E6)
E12. Pseudostate dengan kind=entryPoint "EntryPoint1" (di dalam E5)
E13. Pseudostate dengan kind=exitPoint "ExitPoint1" (di dalam E5)
E14. Activity "entry" (di dalam E5)
E15. Activity "exit" (di dalam E5)
E16. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E12 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E12 ke E13 "T1.3"
R5. Transition dari E13 ke E16 "T3"
R6. Transition dari E8 ke E11 "T1.2"
