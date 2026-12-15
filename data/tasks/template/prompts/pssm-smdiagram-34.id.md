Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 25 elemen dan 8 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Terminate002_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. Activity "entry" (di dalam E8)
E10. Activity "exit" (di dalam E8)
E11. Activity "doActivity" (di dalam E8)
E12. FinalState "FinalState1" (di dalam E6)
E13. Region "Region2" (di dalam E5)
E14. Pseudostate dengan kind=initial "Initial1" (di dalam E13)
E15. State "S2.1" (di dalam E13)
E16. Activity "entry" (di dalam E15)
E17. Pseudostate dengan kind=terminate "Terminate1" (di dalam E13)
E18. Region "Region3" (di dalam E5)
E19. Pseudostate dengan kind=initial "Initial1" (di dalam E18)
E20. State "S3.1" (di dalam E18)
E21. Activity "entry" (di dalam E20)
E22. FinalState "FinalState1" (di dalam E18)
E23. Activity "entry" (di dalam E5)
E24. Activity "exit" (di dalam E5)
E25. Activity "doActivity" (di dalam E5)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E8 ke E12 "T1.2"
R5. Transition dari E15 ke E17 "T2.2"
R6. Transition dari E14 ke E15 "T2.1"
R7. Transition dari E19 ke E20 "T3.1"
R8. Transition dari E20 ke E22 "T3.2"
