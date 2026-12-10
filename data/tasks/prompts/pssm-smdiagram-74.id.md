Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 23 elemen dan 11 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "History001_Test_B$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=deepHistory "DeepHistory1" (di dalam E6)
E8. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E9. State "S1.1" (di dalam E6)
E10. Activity "entry" (di dalam E9)
E11. State "S1.2" (di dalam E6)
E12. Region "Region1" (di dalam E11)
E13. Pseudostate dengan kind=initial "Initial1" (di dalam E12)
E14. State "S1.2.1" (di dalam E12)
E15. Activity "entry" (di dalam E14)
E16. State "S1.2.2" (di dalam E12)
E17. Activity "entry" (di dalam E16)
E18. FinalState "FinalState1" (di dalam E12)
E19. Activity "entry" (di dalam E11)
E20. Activity "exit" (di dalam E11)
E21. FinalState "FinalState1" (di dalam E6)
E22. Activity "entry" (di dalam E5)
E23. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E7 "T2"
R3. Transition dari E5 ke E7 "T3"
R4. Transition dari E5 ke E23 "T4"
R5. Transition dari E8 ke E9 "T1.1"
R6. Transition dari E9 ke E11 "T1.2"
R7. Transition dari E7 ke E11 "T1.4"
R8. Transition dari E11 ke E21 "T1.3"
R9. Transition dari E13 ke E14 "T1.2.1"
R10. Transition dari E14 ke E16 "T1.2.2"
R11. Transition dari E16 ke E18 "T1.2.3"
