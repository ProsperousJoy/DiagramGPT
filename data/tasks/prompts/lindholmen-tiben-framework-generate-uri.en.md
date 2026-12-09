Draw the following UML diagram in UML XMI. It has 10 elements and 7 relationships.
Title: Generate Uri

Elements:
E1. Interaction "Router Int. - Generate URI"
E2. Lifeline "Actor" (inside E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (inside E1)
E4. Lifeline ": Router" (inside E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (inside E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec3" (inside E1)
E7. Lifeline "RouteRule" (inside E1)
E8. BehaviorExecutionSpecification "BehaviorExecSpec1" (inside E1)
E9. Lifeline ": RouteUriManager" (inside E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec2" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E4 "generateUri(routeName, variables)"
R2. Message with messageSort=synchCall from E4 to E7 "getUriPattern()"
R3. Message with messageSort=reply from E7 to E4 "3:uriPattern"
R4. Message with messageSort=synchCall from E4 to E9 "4:generateUri(uriPattern, variables)"
R5. Message with messageSort=reply from E9 to E4 "5:uri"
R6. Message with messageSort=reply from E4 to E2 "6:uri"
R7. Message with messageSort=synchCall from E4 to E4 "7:getRouteRuleByName(routeName)"
