Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 9 elemen dan 7 hubungan.
Judul: First State Diagram

Elemen:
E1. StateMachine "StateMachine1"
E2. Region "Region1" (di dalam E1)
E3. State "Navi On" (di dalam E2)
E4. Region "Region1" (di dalam E3)
E5. Pseudostate dengan kind=initial "Navi On Start" (di dalam E4)
E6. State "No GPS Signal" (di dalam E4)
E7. State "GPS Signal" (di dalam E4)
E8. Pseudostate dengan kind=initial "Start" (di dalam E2)
E9. State "Navi Off" (di dalam E2)

Hubungan:
R1. Transition dari E8 ke E9
R2. Transition dari E9 ke E3
R3. Transition dari E3 ke E9
R4. Transition dari E5 ke E6
R5. Transition dari E6 ke E7
R6. Transition dari E7 ke E6
R7. Transition dari E3 ke E9
