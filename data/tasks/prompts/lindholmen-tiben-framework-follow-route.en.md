Draw the following UML diagram in UML XMI. It has 10 elements and 7 relationships.
Title: Follow Route

Elements:
E1. Interaction "Router Int. - Follow Route"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline "Router" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. Lifeline ": Controller" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E8. Lifeline ": HttpResponse" (inside E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "1:followRoute(route)"
R2. Message with messageSort=createMessage from E4 to E6 "2:instanciateControllerSpecifiedByRoute"
R3. Message with messageSort=synchCall from E4 to E6 "executeAction(action, variables)"
R4. Message with messageSort=createMessage from E6 to E8 "4:generate"
R5. Message with messageSort=synchCall from E6 to E8 "5:setMessage(message)"
R6. Message with messageSort=reply from E6 to E4 "6:httpResponse"
R7. Message with messageSort=synchCall from E4 to E8 "7:sendToClient()"
