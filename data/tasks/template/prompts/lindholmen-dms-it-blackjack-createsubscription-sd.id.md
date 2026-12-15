Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 12 elemen dan 8 hubungan.
Judul: CreateSubscription_SD

Elemen:
E1. Interaction "CreateSubscription_SD"
E2. Lifeline "Client" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec2" (di dalam E1)
E4. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec4" (di dalam E1)
E6. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)
E7. ActionExecutionSpecification "ActionExecSpec6" (di dalam E1)
E8. Lifeline "server" (di dalam E1)
E9. ActionExecutionSpecification "ActionExecSpec1" (di dalam E1)
E10. ActionExecutionSpecification "ActionExecSpec3" (di dalam E1)
E11. ActionExecutionSpecification "ActionExecSpec5" (di dalam E1)
E12. ActionExecutionSpecification "ActionExecSpec7" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E8 "1:FindSubscriptionByCriterias_Request"
R2. Message dengan messageSort=reply dari E8 ke E2 "2:SubscriptionNotFound_Reponse"
R3. Message dengan messageSort=synchCall dari E2 ke E8 "3:SubscribeMe_Request"
R4. Message dengan messageSort=reply dari E8 ke E2 "4:Ok_Response"
R5. Message dengan messageSort=synchCall dari E2 ke E8 "5:CreateSubscription_Request"
R6. Message dengan messageSort=reply dari E8 ke E2 "6:SubscriptionCreated_Reponse"
R7. Message dengan messageSort=synchCall dari E2 ke E8 "7:SubscribeToEvents_Request"
R8. Message dengan messageSort=reply dari E8 ke E2 "8:SubscribeOk_Response"
