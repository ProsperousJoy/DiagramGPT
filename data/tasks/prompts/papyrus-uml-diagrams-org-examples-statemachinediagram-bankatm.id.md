Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 17 hubungan.
Judul: StateMachineDiagram_BankATM

Elemen:
E1. StateMachine "Bank ATM"
E2. Region "Region1" (di dalam E1)
E3. Pseudostate dengan kind=initial "Initial1" (di dalam E2)
E4. State "Off" (di dalam E2)
E5. State "Self test" (di dalam E2)
E6. State "Idle" (di dalam E2)
E7. State "Maintenance" (di dalam E2)
E8. State "Out of Service" (di dalam E2)
E9. State "Serving Customer" (di dalam E2)
E10. Region "Region1" (di dalam E9)
E11. Pseudostate dengan kind=initial "Initial1" (di dalam E10)
E12. FinalState "FinalState2" (di dalam E10)
E13. State "Customer authentification" (di dalam E10)
E14. State "Selecting Customer" (di dalam E10)
E15. State "Transaction" (di dalam E10)

Hubungan:
R1. Transition dari E11 ke E13
R2. Transition dari E13 ke E14
R3. Transition dari E14 ke E15
R4. Transition dari E15 ke E12
R5. Transition dari E4 ke E5 "Turn on / startup"
R6. Transition dari E6 ke E4 "Turn off / Shutdown"
R7. Transition dari E5 ke E6
R8. Transition dari E7 ke E5
R9. Transition dari E5 ke E8 "failure"
R10. Transition dari E8 ke E4 "Turn off / shutdown"
R11. Transition dari E7 ke E8 "failure"
R12. Transition dari E8 ke E7 "service"
R13. Transition dari E6 ke E7 "service"
R14. Transition dari E9 ke E8 "failure"
R15. Transition dari E9 ke E6 "cancel"
R16. Transition dari E6 ke E9 "card insered"
R17. Transition dari E3 ke E4
