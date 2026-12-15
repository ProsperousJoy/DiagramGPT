Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 9 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Entry002_Test_F$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. State "S1.1" (di dalam E5)
E7. Activity "entry" (di dalam E6)
E8. State "S1.2" (di dalam E5)
E9. Activity "entry" (di dalam E8)
E10. FinalState "FinalState1" (di dalam E5)
E11. Pseudostate dengan kind=entryPoint "EntryPoint1" (di dalam E4)
E12. Activity "entry" (di dalam E4)
E13. State "wait" (di dalam E2)
E14. FinalState "FinalState1" (di dalam E2)
E15. State "S2" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E13 "T1"
R2. Transition dari E13 ke E11 "T2"
R3. Transition dari E11 ke E6 "T1.1"
R4. Transition dari E11 ke E8 "T1.2"
R5. Transition dari E6 ke E10 "T1.3"
R6. Transition dari E8 ke E10 "T1.4"
R7. Transition dari E4 ke E14 "T3"
R8. Transition dari E13 ke E15 "T4"
R9. Transition dari E15 ke E14 "T5"
