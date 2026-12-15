Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 13 hubungan.
Judul: BadAccountDiagram

Elemen:
E1. Interaction "BadAccountInteraction"
E2. Lifeline "user" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)
E4. Lifeline "atm" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E6. ActionExecutionSpecification "ActionExecSpec1" (di dalam E1)
E7. ActionExecutionSpecification "ActionExecSpec4" (di dalam E1)
E8. StateInvariant "WaitCard" (di dalam E1)
E9. StateInvariant "WaitPassword" (di dalam E1)
E10. StateInvariant "WaitTakeCard" (di dalam E1)
E11. StateInvariant "WaitCard" (di dalam E1)
E12. Lifeline "consortium" (di dalam E1)
E13. ActionExecutionSpecification "ActionExecSpec2" (di dalam E1)
E14. StateInvariant "WaitVerify" (di dalam E1)
E15. StateInvariant "WaitVerify" (di dalam E1)
E16. Lifeline "bank" (di dalam E1)
E17. ActionExecutionSpecification "ActionExecSpec3" (di dalam E1)
E18. StateInvariant "WaitBankVerify" (di dalam E1)
E19. StateInvariant "WaitBankVerify" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "insertCard"
R2. Message dengan messageSort=synchCall dari E2 ke E4 "enterPassword"
R3. Message dengan messageSort=synchCall dari E4 ke E12 "verifyAccount"
R4. Message dengan messageSort=asynchCall dari E4 ke E2 "requestPassword"
R5. Message dengan messageSort=synchCall dari E12 ke E16 "verifyCardWithBank"
R6. Message dengan messageSort=reply dari E16 ke E12 "badBankAccount"
R7. Message dengan messageSort=reply dari E12 ke E4 "badAccount"
R8. Message dengan messageSort=asynchCall dari E4 ke E2 "badAccountMessage"
R9. Message dengan messageSort=asynchCall dari E4 ke E2 "printReceipt"
R10. Message dengan messageSort=asynchCall dari E4 ke E2 "ejectCard"
R11. Message dengan messageSort=asynchCall dari E4 ke E2 "requestTakeCard"
R12. Message dengan messageSort=synchCall dari E2 ke E4 "takeCard"
R13. Message dengan messageSort=asynchCall dari E4 ke E2 "displayMainScreen"
