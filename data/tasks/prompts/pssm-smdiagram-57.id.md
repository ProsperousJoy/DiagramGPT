Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 20 elemen dan 9 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Event019_Test_E$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. Pseudostate dengan kind=initial "Initial1" (di dalam E5)
E7. State "S1.1" (di dalam E5)
E8. Activity "entry" (di dalam E7)
E9. FinalState "FinalState1" (di dalam E5)
E10. Region "Region2" (di dalam E4)
E11. Pseudostate dengan kind=initial "Initial1" (di dalam E10)
E12. State "S2.1" (di dalam E10)
E13. Region "Region1" (di dalam E12)
E14. Pseudostate dengan kind=initial "Initial1" (di dalam E13)
E15. State "S2.1.1" (di dalam E13)
E16. Activity "entry" (di dalam E15)
E17. FinalState "FinalState1" (di dalam E13)
E18. FinalState "FinalState1" (di dalam E10)
E19. State "wait" (di dalam E2)
E20. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E19 "T1"
R2. Transition dari E19 ke E4 "T2"
R3. Transition dari E6 ke E7 "T1.1"
R4. Transition dari E11 ke E12 "T2.1"
R5. Transition dari E12 ke E18 "T2.2"
R6. Transition dari E7 ke E9 "T1.2"
R7. Transition dari E4 ke E20 "T3"
R8. Transition dari E14 ke E15 "T2.1.1"
R9. Transition dari E15 ke E17 "T2.1.2"
