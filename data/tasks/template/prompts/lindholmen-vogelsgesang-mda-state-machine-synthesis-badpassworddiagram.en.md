Draw the following UML diagram in UML XMI. It has 19 elements and 12 relationships.
Title: BadPasswordDiagram

Elements:
E1. Interaction "BadPasswordInteraction"
E2. Lifeline "bank" (inside E1)
E3. StateInvariant "WaitBankVerify" (inside E1)
E4. StateInvariant "WaitBankVerify" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec2" (inside E1)
E6. Lifeline "consortium" (inside E1)
E7. StateInvariant "WaitVerify" (inside E1)
E8. StateInvariant "WaitVerify" (inside E1)
E9. ActionExecutionSpecification "ActionExecSpec1" (inside E1)
E10. Lifeline "atm" (inside E1)
E11. StateInvariant "WaitPassword" (inside E1)
E12. StateInvariant "WaitPassword" (inside E1)
E13. StateInvariant "WaitTakeCard" (inside E1)
E14. StateInvariant "WaitCard" (inside E1)
E15. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E16. ActionExecutionSpecification "ActionExecSpec3" (inside E1)
E17. ActionExecutionSpecification "ActionExecSpec4" (inside E1)
E18. Lifeline "user" (inside E1)
E19. ActionExecutionSpecification "ActionExecSpec" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E18 to E10 "enterPassword"
R2. Message with messageSort=synchCall from E10 to E6 "verifyAccount"
R3. Message with messageSort=synchCall from E6 to E2 "verifyCardWithBank"
R4. Message with messageSort=reply from E2 to E6 "badBankPassword"
R5. Message with messageSort=reply from E6 to E10 "badPassword"
R6. Message with messageSort=asynchCall from E10 to E18 "requestPassword"
R7. Message with messageSort=synchCall from E18 to E10 "cancel"
R8. Message with messageSort=asynchCall from E10 to E18 "canceledMessage"
R9. Message with messageSort=asynchCall from E10 to E18 "ejectCard"
R10. Message with messageSort=asynchCall from E10 to E18 "requestTakeCard"
R11. Message with messageSort=synchCall from E18 to E10 "takeCard"
R12. Message with messageSort=asynchCall from E10 to E18 "displayMainScreen"
