Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 8 hubungan.
Judul: AddRemoveFavoritesHierarchy_SD

Elemen:
E1. Interaction "AddRemoveFavoritesHierarchy_SD"
E2. Lifeline "Client" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)
E4. ActionExecutionSpecification "ActionExecSpec1" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec3" (di dalam E1)
E6. ActionExecutionSpecification "ActionExecSpec5" (di dalam E1)
E7. Lifeline "server" (di dalam E1)
E8. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E9. ActionExecutionSpecification "ActionExecSpec2" (di dalam E1)
E10. ActionExecutionSpecification "ActionExecSpec4" (di dalam E1)
E11. ActionExecutionSpecification "ActionExecSpec6" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E7 "1:CreateFavoritesHierarchyFolder_Request"
R2. Message dengan messageSort=reply dari E7 ke E2 "4:Ok_Reponse"
R3. Message dengan messageSort=synchCall dari E2 ke E7 "5:DeleteFavoritesHierarchyFolder_Request"
R4. Message dengan messageSort=reply dari E7 ke E2 "6:Ok_Reponse"
R5. Message dengan messageSort=synchCall dari E2 ke E7 "7:SubscribeToEvents_Request"
R6. Message dengan messageSort=reply dari E7 ke E2 "8:SubscibedOk_Response"
R7. Message dengan messageSort=synchCall dari E2 ke E7 "9:UnsubscribeFromEvents_Request"
R8. Message dengan messageSort=reply dari E7 ke E2 "10:UnsubscribeOk_Response"
