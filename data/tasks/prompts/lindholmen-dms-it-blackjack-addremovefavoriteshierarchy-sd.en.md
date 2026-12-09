Draw the following UML diagram in UML XMI. It has 11 elements and 8 relationships.
Title: AddRemoveFavoritesHierarchy_SD

Elements:
E1. Interaction "AddRemoveFavoritesHierarchy_SD"
E2. Lifeline "Client" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec" (inside E1)
E4. ActionExecutionSpecification "ActionExecSpec1" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec3" (inside E1)
E6. ActionExecutionSpecification "ActionExecSpec5" (inside E1)
E7. Lifeline "server" (inside E1)
E8. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E9. ActionExecutionSpecification "ActionExecSpec2" (inside E1)
E10. ActionExecutionSpecification "ActionExecSpec4" (inside E1)
E11. ActionExecutionSpecification "ActionExecSpec6" (inside E1)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E7 "1:CreateFavoritesHierarchyFolder_Request"
R2. Message with messageSort=reply from E7 to E2 "4:Ok_Reponse"
R3. Message with messageSort=synchCall from E2 to E7 "5:DeleteFavoritesHierarchyFolder_Request"
R4. Message with messageSort=reply from E7 to E2 "6:Ok_Reponse"
R5. Message with messageSort=synchCall from E2 to E7 "7:SubscribeToEvents_Request"
R6. Message with messageSort=reply from E7 to E2 "8:SubscibedOk_Response"
R7. Message with messageSort=synchCall from E2 to E7 "9:UnsubscribeFromEvents_Request"
R8. Message with messageSort=reply from E7 to E2 "10:UnsubscribeOk_Response"
