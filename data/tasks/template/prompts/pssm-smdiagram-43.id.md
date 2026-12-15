Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 16 elemen dan 6 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Final001_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1.1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. Pseudostate dengan kind=initial "Initial1" (di dalam E5)
E7. State "S1.1.1" (di dalam E5)
E8. Activity "exit" (di dalam E7)
E9. FinalState "FinalState1" (di dalam E5)
E10. Activity "exit" (di dalam E4)
E11. FinalState "FinalState1" (di dalam E2)
E12. Region "Region2" (di dalam E1)
E13. Pseudostate dengan kind=initial "Initial1" (di dalam E12)
E14. State "S2.1" (di dalam E12)
E15. Activity "exit" (di dalam E14)
E16. FinalState "FinalState1" (di dalam E12)

Hubungan:
R1. Transition dari E3 ke E4 "T1.1"
R2. Transition dari E13 ke E14 "T2.1"
R3. Transition dari E6 ke E7 "T1.1.1"
R4. Transition dari E7 ke E9 "T1.1.2"
R5. Transition dari E4 ke E11 "T1.2"
R6. Transition dari E14 ke E16 "T2.2"
