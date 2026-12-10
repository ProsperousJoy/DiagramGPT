Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 7 hubungan.
Judul: Handle Client Request

Elemen:
E1. Interaction "Router Int. - Handle Client Request"
E2. Lifeline ": Bootstrap" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline ": Router" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)
E7. Lifeline ": RouteRule" (di dalam E1)
E8. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E9. Lifeline ": HttpRequest" (di dalam E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E4 ke E9 "2:createClientRequest"
R2. Message dengan messageSort=reply dari E9 ke E4 "3:HttpRequest"
R3. Message dengan messageSort=asynchCall dari E2 ke E4 "3:loadRoutes(RouteRules)"
R4. Message dengan messageSort=asynchCall dari E2 ke E4 "4:handleCurrentRequest"
R5. Message dengan messageSort=synchCall dari E4 ke E7 "5:matchRequest(HttpRequest)"
R6. Message dengan messageSort=reply dari E7 ke E4 "6:Route"
R7. Message dengan messageSort=synchCall dari E4 ke E4 "7:followRoute(route)"
