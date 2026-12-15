Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 6 hubungan.
Judul: JoinExistingSubscription_SD

Elemen:
E1. Interaction "JoinExistingSubscription_SD"
E2. Lifeline "Client" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)
E4. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec2" (di dalam E1)
E6. ActionExecutionSpecification "ActionExecSpec4" (di dalam E1)
E7. Lifeline "server" (di dalam E1)
E8. ActionExecutionSpecification "ActionExecSpec1" (di dalam E1)
E9. ActionExecutionSpecification "ActionExecSpec3" (di dalam E1)
E10. ActionExecutionSpecification "ActionExecSpec5" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E7 "1:FindSubscriptionByCriterias_Request"
R2. Message dengan messageSort=reply dari E7 ke E2 "2:SubscriptionFound_Reponse"
R3. Message dengan messageSort=synchCall dari E2 ke E7 "3:SubscribeMe_Request"
R4. Message dengan messageSort=reply dari E7 ke E2 "4:Ok_Response"
R5. Message dengan messageSort=synchCall dari E2 ke E7 "5:SubscribeToEvents_Request"
R6. Message dengan messageSort=reply dari E7 ke E2 "6:SubscribeOk_Response"
