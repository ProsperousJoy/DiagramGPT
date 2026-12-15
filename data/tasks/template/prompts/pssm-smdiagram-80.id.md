Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 20 elemen dan 19 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Junction003_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. Pseudostate dengan kind=junction "Junction1" (di dalam E6)
E9. State "S1.1" (di dalam E6)
E10. Pseudostate dengan kind=junction "Junction2" (di dalam E6)
E11. Pseudostate dengan kind=junction "Junction3" (di dalam E6)
E12. State "S1.6" (di dalam E6)
E13. Pseudostate dengan kind=junction "Junction4" (di dalam E6)
E14. State "S1.2" (di dalam E6)
E15. State "S1.3" (di dalam E6)
E16. State "S1.4" (di dalam E6)
E17. State "S1.5" (di dalam E6)
E18. Pseudostate dengan kind=junction "Junction5" (di dalam E6)
E19. FinalState "FinalState1" (di dalam E6)
E20. FinalState "FinalState1" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E9 "T1.1"
R4. Transition dari E9 ke E8 "T1.2"
R5. Transition dari E8 ke E11 "T1.3"
R6. Transition dari E10 ke E12 "T1.4.2"
R7. Transition dari E11 ke E13 "T3.1.1"
R8. Transition dari E13 ke E14 "T3.1.1.1"
R9. Transition dari E13 ke E15 "T3.1.1.2"
R10. Transition dari E11 ke E16 "T3.1.2"
R11. Transition dari E10 ke E17 "T1.4.1"
R12. Transition dari E14 ke E18 "T1.5"
R13. Transition dari E15 ke E18 "T1.6"
R14. Transition dari E16 ke E18 "T1.7"
R15. Transition dari E17 ke E18 "T1.8"
R16. Transition dari E12 ke E18 "T1.9"
R17. Transition dari E18 ke E19 "T1.10"
R18. Transition dari E5 ke E20 "T3"
R19. Transition dari E8 ke E10 "T1.4"
