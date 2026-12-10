Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 5 hubungan.
Judul: SmDiagram

Elemen:
E1. StateMachine "Redefinition001_Test_Redefinition$behavior$2"
E2. Region "Region1" (di dalam E1)
E3. State "S2" (di dalam E2)
E4. Region "Region1" (di dalam E3)
E5. Pseudostate dengan kind=initial "Initial1" (di dalam E4)
E6. State "S2.1" (di dalam E4)
E7. State "S2.2" (di dalam E4)
E8. FinalState "FinalState1" (di dalam E4)
E9. Activity "entry" (di dalam E3)
E10. State "S3" (di dalam E2)
E11. Activity "entry" (di dalam E10)
E12. State "S4" (di dalam E2)
E13. Activity "entry" (di dalam E12)

Hubungan:
R1. Transition dari E10 ke E12 "T4"
R2. Transition dari E12 ke E3 "T5"
R3. Transition dari E5 ke E6 "T2.1"
R4. Transition dari E6 ke E7 "T2.2"
R5. Transition dari E7 ke E8 "T2.3"
