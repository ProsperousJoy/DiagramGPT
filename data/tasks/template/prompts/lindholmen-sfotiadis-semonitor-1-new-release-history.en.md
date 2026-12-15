Draw the following UML diagram in UML XMI. It has 8 elements and 6 relationships.
Title: 1. New Release History 

Elements:
E1. Interaction "2.2.1 New Release History"
E2. Lifeline "Lifeline" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec" (inside E1)
E4. Lifeline "Lifeline0" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E6. Lifeline (no label) (inside E1)
E7. ActionExecutionSpecification "ActionExecSpec3" (inside E1)
E8. DestructionOccurrenceSpecification "DestructionOccurrenceSpecification0" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "createNewHistory_Message"
R2. Message with messageSort=synchCall from E4 to E6 "getReleaseHistory_Message"
R3. Message with messageSort=reply from E6 to E4 "ReleaseHistory"
R4. Message with messageSort=asynchCall from E4 to E2 "setRHList_Message"
R5. Message with messageSort=asynchCall from E4 to E2 "setLawsValidity_Message"
R6. Message with messageSort=asynchCall from E4 to E2 "redraw_Message"
