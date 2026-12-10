Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 10 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Event010_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "waiting" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Activity "entry" (di dalam E8)
E10. State "S1.2" (di dalam E6)
E11. Activity "entry" (di dalam E10)
E12. State "S1.3" (di dalam E6)
E13. Activity "entry" (di dalam E12)
E14. FinalState "FinalState1" (di dalam E6)
E15. Activity "entry" (di dalam E5)
E16. State "S2" (di dalam E2)
E17. Activity "entry" (di dalam E16)
E18. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E4 ke E16 "T3"
R4. Transition dari E16 ke E18 "T5"
R5. Transition dari E5 ke E18 "T4"
R6. Transition dari E7 ke E8 "T1.1"
R7. Transition dari E8 ke E10 "T1.2"
R8. Transition dari E8 ke E12 "T1.3"
R9. Transition dari E10 ke E14 "T1.4"
R10. Transition dari E12 ke E14 "T1.5"
