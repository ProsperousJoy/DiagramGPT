Draw the following UML diagram in UML XMI. It has 7 elements and 3 relationships.
Title: 3. Return to Main View

Elements:
E1. Interaction "2.2.3 Returnt to Main View"
E2. Lifeline "Lifeline" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec" (inside E1)
E4. Lifeline "Lifeline0" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E6. Lifeline "Lifeline1" (inside E1)
E7. ActionExecutionSpecification "ActionExecSpec1" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "showMainView_Message"
R2. Message with messageSort=asynchCall from E4 to E2 "hide_Message"
R3. Message with messageSort=synchCall from E4 to E6 "show_Message"
