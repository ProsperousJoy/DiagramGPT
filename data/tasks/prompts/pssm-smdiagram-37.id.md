Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 14 elemen dan 6 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Transition011_Test_B$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. Pseudostate dengan kind=initial "Initial1" (di dalam E5)
E7. State "S1.1" (di dalam E5)
E8. Activity "entry" (di dalam E7)
E9. FinalState "FinalState1" (di dalam E5)
E10. Pseudostate dengan kind=entryPoint "EntryPoint1" (di dalam E4)
E11. Activity "entry" (di dalam E4)
E12. Activity "exit" (di dalam E4)
E13. State "wait" (di dalam E2)
E14. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E13 "T1"
R2. Transition dari E13 ke E10 "T2"
R3. Transition dari E6 ke E7 "T1.1"
R4. Transition dari E10 ke E4 "T1.3"
R5. Transition dari E7 ke E9 "T1.2"
R6. Transition dari E4 ke E14 "T3"
