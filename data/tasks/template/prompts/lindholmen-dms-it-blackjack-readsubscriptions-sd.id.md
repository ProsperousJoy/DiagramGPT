Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 14 elemen dan 10 hubungan.
Judul: ReadSubscriptions_SD

Elemen:
E1. Interaction "Read subscriptions"
E2. Lifeline "Client" (di dalam E1)
E3. ActionExecutionSpecification "FetchScubscriptionStructure" (di dalam E1)
E4. ActionExecutionSpecification "Fetch" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec6" (di dalam E1)
E6. ActionExecutionSpecification "ActionExecSpec4" (di dalam E1)
E7. ActionExecutionSpecification "FetchSubcriptions" (di dalam E1)
E8. ActionExecutionSpecification "ActionExecSpec8" (di dalam E1)
E9. Lifeline "server" (di dalam E1)
E10. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E11. ActionExecutionSpecification "ActionExecSpec3" (di dalam E1)
E12. ActionExecutionSpecification "ActionExecSpec5" (di dalam E1)
E13. ActionExecutionSpecification "ActionExecSpec7" (di dalam E1)
E14. ActionExecutionSpecification "ActionExecSpec9" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=reply dari E9 ke E2 "2:SubscriptionTree_Reponse"
R2. Message dengan messageSort=synchCall dari E2 ke E9 "5:GetSubscriptionContentRange_Request"
R3. Message dengan messageSort=synchCall dari E2 ke E9 "1:GetSubscriptionTree_Request"
R4. Message dengan messageSort=reply dari E9 ke E2 "6:SubscriptionContent_Reponse"
R5. Message dengan messageSort=synchCall dari E2 ke E9 "7:GetSubscriptionContentRange_Request"
R6. Message dengan messageSort=reply dari E9 ke E2 "8:SubscriptionContent_Reponse"
R7. Message dengan messageSort=synchCall dari E2 ke E9 "3:SubscribeToEvents_Request"
R8. Message dengan messageSort=reply dari E9 ke E2 "4:SubscribedOk_Response"
R9. Message dengan messageSort=synchCall dari E2 ke E9 "9:UnsubscribeFromEvents_Request"
R10. Message dengan messageSort=reply dari E9 ke E2 "10:UnsubscribeOk_Response"
