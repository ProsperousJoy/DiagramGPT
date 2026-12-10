Draw the following UML diagram in UML XMI. It has 9 elements and 5 relationships.
Title: Forward To Route

Elements:
E1. Interaction "Router Int. - Forward Route"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline "Router" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)
E8. Lifeline ": RouteRule" (inside E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "forwardToRoute(routeName, variables)"
R2. Message with messageSort=synchCall from E4 to E8 "2:getRoute(variables)"
R3. Message with messageSort=reply from E8 to E4 "3:route"
R4. Message with messageSort=synchCall from E4 to E4 "4:getRouteRuleByName(routeName)"
R5. Message with messageSort=synchCall from E4 to E4 "5:followRoute(route)"
