Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 5 hubungan.
Judul: Entering_005_Test

Elemen:
E1. StateMachine "Entering005_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. State "S1.1" (di dalam E5)
E7. Region "Region1" (di dalam E6)
E8. State "S1.1.1" (di dalam E7)
E9. Activity "entry" (di dalam E8)
E10. Pseudostate dengan kind=initial "Initial1" (di dalam E7)
E11. FinalState "FS1.1.1" (di dalam E7)
E12. Activity "entry" (di dalam E6)
E13. Pseudostate dengan kind=initial "Initial1" (di dalam E5)
E14. Activity "entry" (di dalam E4)
E15. State "waiting" (di dalam E2)

Hubungan:
R1. Transition dari E13 ke E6 "T1.1"
R2. Transition dari E3 ke E15 "T1"
R3. Transition dari E10 ke E8 "T1.1.1"
R4. Transition dari E8 ke E11 "T1.1.2"
R5. Transition dari E15 ke E8 "T2"
