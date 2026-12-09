Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 20 elemen dan 6 hubungan.
Judul: TransitionExecutionAlgorithmTest

Elemen:
E1. StateMachine "TransitionExecutionAlgorithm_Test$behavior$1"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "S1" (di dalam E2)
E5. Region "Region1" (di dalam E4)
E6. State "S1.1" (di dalam E5)
E7. Activity "exit" (di dalam E6)
E8. Pseudostate dengan kind=initial "Initial1" (di dalam E5)
E9. Pseudostate dengan kind=exitPoint "ExitPoint1" (di dalam E4)
E10. Activity "exit" (di dalam E4)
E11. State "S2" (di dalam E2)
E12. Region "Region1" (di dalam E11)
E13. State "S2.1" (di dalam E12)
E14. Region "T1.1" (di dalam E13)
E15. State "S2.1.1" (di dalam E14)
E16. Activity "entry" (di dalam E15)
E17. Pseudostate dengan kind=entryPoint "EntryPoint1" (di dalam E13)
E18. Activity "entry" (di dalam E13)
E19. Activity "entry" (di dalam E11)
E20. State "Waiting" (di dalam E2)

Hubungan:
R1. Transition dari E3 ke E20
R2. Transition dari E17 ke E15 "T2.1"
R3. Transition dari E6 ke E9 "T1.2"
R4. Transition dari E8 ke E6 "T1.1"
R5. Transition dari E9 ke E17 "T2"
R6. Transition dari E20 ke E4 "T1"
