Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 9 elemen dan 5 hubungan.
Judul: Forward To Route

Elemen:
E1. Interaction "Router Int. - Forward Route"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline "Router" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)
E8. Lifeline ": RouteRule" (di dalam E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "forwardToRoute(routeName, variables)"
R2. Message dengan messageSort=synchCall dari E4 ke E8 "2:getRoute(variables)"
R3. Message dengan messageSort=reply dari E8 ke E4 "3:route"
R4. Message dengan messageSort=synchCall dari E4 ke E4 "4:getRouteRuleByName(routeName)"
R5. Message dengan messageSort=synchCall dari E4 ke E4 "5:followRoute(route)"
