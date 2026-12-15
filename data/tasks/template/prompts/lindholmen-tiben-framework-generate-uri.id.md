Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 7 hubungan.
Judul: Generate Uri

Elemen:
E1. Interaction "Router Int. - Generate URI"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline ": Router" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)
E7. Lifeline "RouteRule" (di dalam E1)
E8. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E9. Lifeline ": RouteUriManager" (di dalam E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "generateUri(routeName, variables)"
R2. Message dengan messageSort=synchCall dari E4 ke E7 "getUriPattern()"
R3. Message dengan messageSort=reply dari E7 ke E4 "3:uriPattern"
R4. Message dengan messageSort=synchCall dari E4 ke E9 "4:generateUri(uriPattern, variables)"
R5. Message dengan messageSort=reply dari E9 ke E4 "5:uri"
R6. Message dengan messageSort=reply dari E4 ke E2 "6:uri"
R7. Message dengan messageSort=synchCall dari E4 ke E4 "7:getRouteRuleByName(routeName)"
