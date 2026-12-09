Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 25 elemen dan 14 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Junction004_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. Pseudostate dengan kind=initial "Initial1" (di dalam E5)
E7. State "S1.1" (di dalam E5)
E8. Activity "entry" (di dalam E7)
E9. Pseudostate dengan kind=junction "Junction1" (di dalam E5)
E10. State "S1.2" (di dalam E5)
E11. Activity "exit" (di dalam E10)
E12. FinalState "FinalState1" (di dalam E5)
E13. Region "Region2" (di dalam E4)
E14. Pseudostate dengan kind=initial "Initial1" (di dalam E13)
E15. Pseudostate dengan kind=junction "Junction1" (di dalam E13)
E16. State "S2.1" (di dalam E13)
E17. Activity "entry" (di dalam E16)
E18. State "S2.2" (di dalam E13)
E19. Activity "entry" (di dalam E18)
E20. Pseudostate dengan kind=junction "Junction2" (di dalam E13)
E21. Activity "entry" (di dalam E4)
E22. Activity "exit" (di dalam E4)
E23. State "wait" (di dalam E2)
E24. FinalState "FinalState1" (di dalam E2)
E25. State "S2" (di dalam E2)

Hubungan:
R1. Transition dari E6 ke E7 "T1.1"
R2. Transition dari E3 ke E23 "T1"
R3. Transition dari E23 ke E9 "T2"
R4. Transition dari E9 ke E7 "T1.2"
R5. Transition dari E9 ke E10 "T1.3"
R6. Transition dari E10 ke E12 "T1.4"
R7. Transition dari E14 ke E15 "T2.1"
R8. Transition dari E15 ke E16 "T2.2"
R9. Transition dari E15 ke E18 "T2.3"
R10. Transition dari E16 ke E20 "T2.4"
R11. Transition dari E18 ke E20 "T2.5"
R12. Transition dari E20 ke E24 "T2.6"
R13. Transition dari E23 ke E25 "T3"
R14. Transition dari E25 ke E24 "T4"
