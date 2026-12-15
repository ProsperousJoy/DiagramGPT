Draw the following UML diagram in UML XMI. It has 19 elements and 13 relationships.
Title: BadAccountDiagram

Elements:
E1. Interaction "BadAccountInteraction"
E2. Lifeline "user" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec" (inside E1)
E4. Lifeline "atm" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E6. ActionExecutionSpecification "ActionExecSpec1" (inside E1)
E7. ActionExecutionSpecification "ActionExecSpec4" (inside E1)
E8. StateInvariant "WaitCard" (inside E1)
E9. StateInvariant "WaitPassword" (inside E1)
E10. StateInvariant "WaitTakeCard" (inside E1)
E11. StateInvariant "WaitCard" (inside E1)
E12. Lifeline "consortium" (inside E1)
E13. ActionExecutionSpecification "ActionExecSpec2" (inside E1)
E14. StateInvariant "WaitVerify" (inside E1)
E15. StateInvariant "WaitVerify" (inside E1)
E16. Lifeline "bank" (inside E1)
E17. ActionExecutionSpecification "ActionExecSpec3" (inside E1)
E18. StateInvariant "WaitBankVerify" (inside E1)
E19. StateInvariant "WaitBankVerify" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "insertCard"
R2. Message with messageSort=synchCall from E2 to E4 "enterPassword"
R3. Message with messageSort=synchCall from E4 to E12 "verifyAccount"
R4. Message with messageSort=asynchCall from E4 to E2 "requestPassword"
R5. Message with messageSort=synchCall from E12 to E16 "verifyCardWithBank"
R6. Message with messageSort=reply from E16 to E12 "badBankAccount"
R7. Message with messageSort=reply from E12 to E4 "badAccount"
R8. Message with messageSort=asynchCall from E4 to E2 "badAccountMessage"
R9. Message with messageSort=asynchCall from E4 to E2 "printReceipt"
R10. Message with messageSort=asynchCall from E4 to E2 "ejectCard"
R11. Message with messageSort=asynchCall from E4 to E2 "requestTakeCard"
R12. Message with messageSort=synchCall from E2 to E4 "takeCard"
R13. Message with messageSort=asynchCall from E4 to E2 "displayMainScreen"
