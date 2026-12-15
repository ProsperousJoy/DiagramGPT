Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 22 elemen dan 10 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Deferred004_Test_B$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Region "Region1" (di dalam E8)
E10. Pseudostate dengan kind=initial "Initial1" (di dalam E9)
E11. State "S1.1.1" (di dalam E9)
E12. Activity "exit" (di dalam E11)
E13. FinalState "FinalState1" (di dalam E9)
E14. Activity "exit" (di dalam E8)
E15. FinalState "FinalState1" (di dalam E6)
E16. Region "Region2" (di dalam E5)
E17. Pseudostate dengan kind=initial "Initial1" (di dalam E16)
E18. State "S2.1" (di dalam E16)
E19. Activity "exit" (di dalam E18)
E20. FinalState "FinalState1" (di dalam E16)
E21. Activity "exit" (di dalam E5)
E22. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E10 ke E11 "T1.1.1"
R5. Transition dari E11 ke E13 "T1.1.2"
R6. Transition dari E17 ke E18 "T2.1"
R7. Transition dari E18 ke E20 "T2.2"
R8. Transition dari E5 ke E22 "T3"
R9. Transition dari E8 ke E15 "T1.2"
R10. Transition dari E18 ke E20 "T2.3"
