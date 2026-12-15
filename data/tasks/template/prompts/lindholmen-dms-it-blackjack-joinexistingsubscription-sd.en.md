Draw the following UML diagram in UML XMI. It has 10 elements and 6 relationships.
Title: JoinExistingSubscription_SD

Elements:
E1. Interaction "JoinExistingSubscription_SD"
E2. Lifeline "Client" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec" (inside E1)
E4. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec2" (inside E1)
E6. ActionExecutionSpecification "ActionExecSpec4" (inside E1)
E7. Lifeline "server" (inside E1)
E8. ActionExecutionSpecification "ActionExecSpec1" (inside E1)
E9. ActionExecutionSpecification "ActionExecSpec3" (inside E1)
E10. ActionExecutionSpecification "ActionExecSpec5" (inside E1)

Relationships:
R1. Message with messageSort=synchCall from E2 to E7 "1:FindSubscriptionByCriterias_Request"
R2. Message with messageSort=reply from E7 to E2 "2:SubscriptionFound_Reponse"
R3. Message with messageSort=synchCall from E2 to E7 "3:SubscribeMe_Request"
R4. Message with messageSort=reply from E7 to E2 "4:Ok_Response"
R5. Message with messageSort=synchCall from E2 to E7 "5:SubscribeToEvents_Request"
R6. Message with messageSort=reply from E7 to E2 "6:SubscribeOk_Response"
