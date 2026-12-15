Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 7 hubungan.
Judul: Follow Route

Elemen:
E1. Interaction "Router Int. - Follow Route"
E2. Lifeline "Actor" (di dalam E1)
E3. BehaviorExecutionSpecification "BehaviorExecSpec" (di dalam E1)
E4. Lifeline "Router" (di dalam E1)
E5. BehaviorExecutionSpecification "BehaviorExecSpec0" (di dalam E1)
E6. Lifeline ": Controller" (di dalam E1)
E7. BehaviorExecutionSpecification "BehaviorExecSpec1" (di dalam E1)
E8. Lifeline ": HttpResponse" (di dalam E1)
E9. BehaviorExecutionSpecification "BehaviorExecSpec2" (di dalam E1)
E10. BehaviorExecutionSpecification "BehaviorExecSpec3" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "1:followRoute(route)"
R2. Message dengan messageSort=createMessage dari E4 ke E6 "2:instanciateControllerSpecifiedByRoute"
R3. Message dengan messageSort=synchCall dari E4 ke E6 "executeAction(action, variables)"
R4. Message dengan messageSort=createMessage dari E6 ke E8 "4:generate"
R5. Message dengan messageSort=synchCall dari E6 ke E8 "5:setMessage(message)"
R6. Message dengan messageSort=reply dari E6 ke E4 "6:httpResponse"
R7. Message dengan messageSort=synchCall dari E4 ke E8 "7:sendToClient()"
