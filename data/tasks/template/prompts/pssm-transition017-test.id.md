Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 20 elemen dan 9 hubungan.
Judul: Transition017_Test

Elemen:
E1. StateMachine "Transition017_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "waiting" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region2" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. FinalState "FinalState1" (di dalam E6)
E9. State "S2.1" (di dalam E6)
E10. Region "Region3" (di dalam E5)
E11. Pseudostate dengan kind=initial "Initial1" (di dalam E10)
E12. State "S3.1" (di dalam E10)
E13. Region "Region1" (di dalam E12)
E14. Pseudostate dengan kind=initial "Initial1" (di dalam E13)
E15. State "S3.1.1" (di dalam E13)
E16. FinalState "FinalState1" (di dalam E13)
E17. Activity "doActivity" (di dalam E12)
E18. FinalState "FinalState1" (di dalam E10)
E19. Activity "entry" (di dalam E5)
E20. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E9 "T2.1"
R4. Transition dari E5 ke E20 "T3"
R5. Transition dari E9 ke E8 "T2.2"
R6. Transition dari E11 ke E12 "T3.1"
R7. Transition dari E12 ke E18 "T3.2"
R8. Transition dari E14 ke E15 "T3.1.1"
R9. Transition dari E15 ke E16 "T3.1.2"
