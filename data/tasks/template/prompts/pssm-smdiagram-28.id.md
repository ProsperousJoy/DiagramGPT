Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 27 elemen dan 15 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Standalone001_Test"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "wait" (di dalam E2)
E5. State "S1" (di dalam E2)
E6. Region "Region1" (di dalam E5)
E7. Pseudostate dengan kind=initial "Initial1" (di dalam E6)
E8. State "S1.2" (di dalam E6)
E9. Activity "entry" (di dalam E8)
E10. State "S1.3" (di dalam E6)
E11. Activity "entry" (di dalam E10)
E12. State "S1.1" (di dalam E6)
E13. Pseudostate dengan kind=choice "Choice1" (di dalam E6)
E14. Pseudostate dengan kind=exitPoint "ExitPoint1" (di dalam E5)
E15. FinalState "FS1" (di dalam E2)
E16. State "S2" (di dalam E2)
E17. Region "Region1" (di dalam E16)
E18. Pseudostate dengan kind=initial "Initial1" (di dalam E17)
E19. State "S2.1" (di dalam E17)
E20. Activity "entry" (di dalam E19)
E21. FinalState "FSR1" (di dalam E17)
E22. Region "Region2" (di dalam E16)
E23. Pseudostate dengan kind=initial "Initial1" (di dalam E22)
E24. State "S2.2" (di dalam E22)
E25. Activity "doActivity" (di dalam E24)
E26. FinalState "FSR2" (di dalam E22)
E27. Pseudostate dengan kind=entryPoint "EntryPoint1" (di dalam E16)

Hubungan:
R1. Transition dari E3 ke E4 "T1"
R2. Transition dari E4 ke E5 "T2"
R3. Transition dari E7 ke E12 "T1.1"
R4. Transition dari E12 ke E8 "T1.2"
R5. Transition dari E12 ke E10 "T1.3"
R6. Transition dari E8 ke E13 "T1.4"
R7. Transition dari E10 ke E13 "T1.5"
R8. Transition dari E13 ke E14 "T1.7"
R9. Transition dari E13 ke E12 "T1.6"
R10. Transition dari E14 ke E27 "T3"
R11. Transition dari E16 ke E15 "T4"
R12. Transition dari E18 ke E19 "T1.1"
R13. Transition dari E19 ke E21 "T1.2"
R14. Transition dari E23 ke E24 "T2.1"
R15. Transition dari E24 ke E26 "T2.2"
