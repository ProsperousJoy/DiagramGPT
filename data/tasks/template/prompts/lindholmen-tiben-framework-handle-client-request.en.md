Draw the following UML diagram in UML XMI. It has 10 elements and 7 relationships.
Title: Handle Client Request

Elements:
E1. Interaction "Router Int. - Handle Client Request"
E2. Lifeline ": Bootstrap" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline ": Router" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)
E7. Lifeline ": RouteRule" (inside E1)
E8. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E9. Lifeline ": HttpRequest" (inside E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E4 to E9 "2:createClientRequest"
R2. Message with messageSort=reply from E9 to E4 "3:HttpRequest"
R3. Message with messageSort=asynchCall from E2 to E4 "3:loadRoutes(RouteRules)"
R4. Message with messageSort=asynchCall from E2 to E4 "4:handleCurrentRequest"
R5. Message with messageSort=synchCall from E4 to E7 "5:matchRequest(HttpRequest)"
R6. Message with messageSort=reply from E7 to E4 "6:Route"
R7. Message with messageSort=synchCall from E4 to E4 "7:followRoute(route)"
