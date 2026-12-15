Draw the following UML diagram in UML XMI. It has 12 elements and 8 relationships.
Title: CreateSubscription_SD

Elements:
E1. Interaction "CreateSubscription_SD"
E2. Lifeline "Client" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec2" (inside E1)
E4. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec4" (inside E1)
E6. ActionExecutionSpecification "ActionExecSpec" (inside E1)
E7. ActionExecutionSpecification "ActionExecSpec6" (inside E1)
E8. Lifeline "server" (inside E1)
E9. ActionExecutionSpecification "ActionExecSpec1" (inside E1)
E10. ActionExecutionSpecification "ActionExecSpec3" (inside E1)
E11. ActionExecutionSpecification "ActionExecSpec5" (inside E1)
E12. ActionExecutionSpecification "ActionExecSpec7" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E8 "1:FindSubscriptionByCriterias_Request"
R2. Message with messageSort=reply from E8 to E2 "2:SubscriptionNotFound_Reponse"
R3. Message with messageSort=synchCall from E2 to E8 "3:SubscribeMe_Request"
R4. Message with messageSort=reply from E8 to E2 "4:Ok_Response"
R5. Message with messageSort=synchCall from E2 to E8 "5:CreateSubscription_Request"
R6. Message with messageSort=reply from E8 to E2 "6:SubscriptionCreated_Reponse"
R7. Message with messageSort=synchCall from E2 to E8 "7:SubscribeToEvents_Request"
R8. Message with messageSort=reply from E8 to E2 "8:SubscribeOk_Response"
