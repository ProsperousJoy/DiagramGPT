Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 12 hubungan.
Judul: BadPasswordDiagram

Elemen:
E1. Interaction "BadPasswordInteraction"
E2. Lifeline "bank" (di dalam E1)
E3. StateInvariant "WaitBankVerify" (di dalam E1)
E4. StateInvariant "WaitBankVerify" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec2" (di dalam E1)
E6. Lifeline "consortium" (di dalam E1)
E7. StateInvariant "WaitVerify" (di dalam E1)
E8. StateInvariant "WaitVerify" (di dalam E1)
E9. ActionExecutionSpecification "ActionExecSpec1" (di dalam E1)
E10. Lifeline "atm" (di dalam E1)
E11. StateInvariant "WaitPassword" (di dalam E1)
E12. StateInvariant "WaitPassword" (di dalam E1)
E13. StateInvariant "WaitTakeCard" (di dalam E1)
E14. StateInvariant "WaitCard" (di dalam E1)
E15. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E16. ActionExecutionSpecification "ActionExecSpec3" (di dalam E1)
E17. ActionExecutionSpecification "ActionExecSpec4" (di dalam E1)
E18. Lifeline "user" (di dalam E1)
E19. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E18 ke E10 "enterPassword"
R2. Message dengan messageSort=synchCall dari E10 ke E6 "verifyAccount"
R3. Message dengan messageSort=synchCall dari E6 ke E2 "verifyCardWithBank"
R4. Message dengan messageSort=reply dari E2 ke E6 "badBankPassword"
R5. Message dengan messageSort=reply dari E6 ke E10 "badPassword"
R6. Message dengan messageSort=asynchCall dari E10 ke E18 "requestPassword"
R7. Message dengan messageSort=synchCall dari E18 ke E10 "cancel"
R8. Message dengan messageSort=asynchCall dari E10 ke E18 "canceledMessage"
R9. Message dengan messageSort=asynchCall dari E10 ke E18 "ejectCard"
R10. Message dengan messageSort=asynchCall dari E10 ke E18 "requestTakeCard"
R11. Message dengan messageSort=synchCall dari E18 ke E10 "takeCard"
R12. Message dengan messageSort=asynchCall dari E10 ke E18 "displayMainScreen"
