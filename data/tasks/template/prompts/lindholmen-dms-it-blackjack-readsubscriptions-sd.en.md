Draw the following UML diagram in UML XMI. It has 14 elements and 10 relationships.
Title: ReadSubscriptions_SD

Elements:
E1. Interaction "Read subscriptions"
E2. Lifeline "Client" (inside E1)
E3. ActionExecutionSpecification "FetchScubscriptionStructure" (inside E1)
E4. ActionExecutionSpecification "Fetch" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec6" (inside E1)
E6. ActionExecutionSpecification "ActionExecSpec4" (inside E1)
E7. ActionExecutionSpecification "FetchSubcriptions" (inside E1)
E8. ActionExecutionSpecification "ActionExecSpec8" (inside E1)
E9. Lifeline "server" (inside E1)
E10. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E11. ActionExecutionSpecification "ActionExecSpec3" (inside E1)
E12. ActionExecutionSpecification "ActionExecSpec5" (inside E1)
E13. ActionExecutionSpecification "ActionExecSpec7" (inside E1)
E14. ActionExecutionSpecification "ActionExecSpec9" (inside E1)

Relationships:
R1. Message with messageSort=reply from E9 to E2 "2:SubscriptionTree_Reponse"
R2. Message with messageSort=synchCall from E2 to E9 "5:GetSubscriptionContentRange_Request"
R3. Message with messageSort=synchCall from E2 to E9 "1:GetSubscriptionTree_Request"
R4. Message with messageSort=reply from E9 to E2 "6:SubscriptionContent_Reponse"
R5. Message with messageSort=synchCall from E2 to E9 "7:GetSubscriptionContentRange_Request"
R6. Message with messageSort=reply from E9 to E2 "8:SubscriptionContent_Reponse"
R7. Message with messageSort=synchCall from E2 to E9 "3:SubscribeToEvents_Request"
R8. Message with messageSort=reply from E9 to E2 "4:SubscribedOk_Response"
R9. Message with messageSort=synchCall from E2 to E9 "9:UnsubscribeFromEvents_Request"
R10. Message with messageSort=reply from E9 to E2 "10:UnsubscribeOk_Response"
