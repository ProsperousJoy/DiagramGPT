Draw the following UML diagram in UML XMI. It has 11 elements and 7 relationships.
Title: Redirect To Route

Elements:
E1. Interaction "Router Int. - Redirect to Route"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline "Router" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. Lifeline ": RouteRule" (inside E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E8. Lifeline "HttpResponse" (inside E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)
E10. Lifeline ": HttpResponse" (inside E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "1:redirectToRoute(routeName, variables)"
R2. Message with messageSort=asynchCall from E4 to E4 "2:getRouteRuleByName(routeName)"
R3. Message with messageSort=synchCall from E4 to E6 "3:getRoute(variables)"
R4. Message with messageSort=reply from E6 to E4 "4:route"
R5. Message with messageSort=synchCall from E4 to E8 "5:createRedirectResponse(uri, false)"
R6. Message with messageSort=reply from E8 to E4 "6:httpResponse"
R7. Message with messageSort=synchCall from E4 to E10 "7:sendToClient()"
