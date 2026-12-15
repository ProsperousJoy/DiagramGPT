Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 25 elemen dan 14 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Event016_Test_B$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.1" (di dalam E6)
E9. State "S1.2" (di dalam E6)
E10. Activity "exit" (di dalam E9)
E11. Region "Region2" (di dalam E5)
E12. Pseudostate dengan kind=initial "Initial1" (di dalam E11)
E13. State "S2.1" (di dalam E11)
E14. Region "Region1" (di dalam E13)
E15. Pseudostate dengan kind=initial "Initial1" (di dalam E14)
E16. State "S2.1.1" (di dalam E14)
E17. FinalState "FinalState1" (di dalam E14)
E18. Region "Region2" (di dalam E13)
E19. Pseudostate dengan kind=initial "Initial1" (di dalam E18)
E20. State "S2.2.1" (di dalam E18)
E21. FinalState "FinalState1" (di dalam E18)
E22. Activity "exit" (di dalam E13)
E23. State "S2.2" (di dalam E11)
E24. Activity "exit" (di dalam E5)
E25. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E8 "T1.1"
R4. Transition dari E8 ke E9 "T1.2"
R5. Transition dari E8 ke E9 "T1.3"
R6. Transition dari E12 ke E13 "T2.1"
R7. Transition dari E15 ke E16 "T2.1.1"
R8. Transition dari E19 ke E20 "T2.2.1"
R9. Transition dari E16 ke E17 "T2.1.2"
R10. Transition dari E20 ke E21 "T2.2.2"
R11. Transition dari E13 ke E23 "T2.2"
R12. Transition dari E13 ke E23 "T2.3"
R13. Transition dari E5 ke E25 "T3"
R14. Transition dari E13 ke E23 "T2.4"
