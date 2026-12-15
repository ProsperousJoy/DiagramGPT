Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 7 hubungan.
Judul: Redirect To Route

Elemen:
E1. Interaction "Router Int. - Redirect to Route"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline "Router" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. Lifeline ": RouteRule" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E8. Lifeline "HttpResponse" (di dalam E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E10. Lifeline ": HttpResponse" (di dalam E1)
E11. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "1:redirectToRoute(routeName, variables)"
R2. Message dengan messageSort=asynchCall dari E4 ke E4 "2:getRouteRuleByName(routeName)"
R3. Message dengan messageSort=synchCall dari E4 ke E6 "3:getRoute(variables)"
R4. Message dengan messageSort=reply dari E6 ke E4 "4:route"
R5. Message dengan messageSort=synchCall dari E4 ke E8 "5:createRedirectResponse(uri, false)"
R6. Message dengan messageSort=reply dari E8 ke E4 "6:httpResponse"
R7. Message dengan messageSort=synchCall dari E4 ke E10 "7:sendToClient()"
