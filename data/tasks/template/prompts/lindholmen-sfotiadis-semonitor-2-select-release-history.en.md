Draw the following UML diagram in UML XMI. It has 5 elements and 3 relationships.
Title: 2. Select Release History

Elements:
E1. Interaction "2.2.2 Select Release History"
E2. Lifeline "Lifeline" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec" (inside E1)
E4. Lifeline "Lifeline0" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec0" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "selectRH_Message"
R2. Message with messageSort=asynchCall from E4 to E2 "setLawsValidity_Message"
R3. Message with messageSort=asynchCall from E4 to E2 "redraw_Message"
