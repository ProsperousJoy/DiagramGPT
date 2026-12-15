Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 30 elemen dan 14 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "History001_Test_C$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Activity "exit" (di dalam E8)
E10. State "S1.2" (di dalam E6)
E11. Activity "entry" (di dalam E10)
E12. FinalState "FinalState1" (di dalam E6)
E13. Region "Region2" (di dalam E5)
E14. Pseudostate dengan kind=initial "Initial1" (di dalam E13)
E15. State "S2.1" (di dalam E13)
E16. State "S2.2" (di dalam E13)
E17. Region "Region1" (di dalam E16)
E18. Pseudostate dengan kind=initial "Initial1" (di dalam E17)
E19. State "S2.2.1" (di dalam E17)
E20. Activity "exit" (di dalam E19)
E21. State "S2.2.2" (di dalam E17)
E22. Activity "entry" (di dalam E21)
E23. FinalState "FinalState1" (di dalam E17)
E24. Activity "entry" (di dalam E16)
E25. FinalState "FinalState1" (di dalam E13)
E26. Pseudostate dengan kind=deepHistory "DeepHistory1" (di dalam E13)
E27. Activity "entry" (di dalam E5)
E28. Activity "exit" (di dalam E5)
E29. State "S2" (di dalam E2)
E30. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E7 ke E8 "T1.1"
R3. Transition dari E14 ke E15 "T2.1"
R4. Transition dari E15 ke E16 "T2.2"
R5. Transition dari E16 ke E25
R6. Transition dari E18 ke E19 "T2.2.1"
R7. Transition dari E19 ke E21 "T2.2.2"
R8. Transition dari E8 ke E10 "T1.2"
R9. Transition dari E10 ke E12 "T1.3"
R10. Transition dari E5 ke E29 "T3"
R11. Transition dari E29 ke E26 "T4"
R12. Transition dari E4 ke E5 "T2"
R13. Transition dari E21 ke E23 "T2.2.3"
R14. Transition dari E5 ke E30 "T5"
