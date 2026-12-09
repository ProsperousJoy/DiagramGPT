Draw the following UML diagram in UML XMI. It has 14 elements and 9 relationships.
Title: ReadFavorites_SD

Elements:
E1. Interaction "ReadFavorites_SD"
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
R1. Message with messageSort=reply from E9 to E2 "2:FavoritesTree_Reponse"
R2. Message with messageSort=synchCall from E2 to E9 "1:GetFavoritesTree_Request"
R3. Message with messageSort=reply from E9 to E2 "4:FavoritesFolderContent_Reponse"
R4. Message with messageSort=synchCall from E2 to E9 "5:GetFavoritesFolderContentRange_Request"
R5. Message with messageSort=reply from E9 to E2 "6:FavoritesContent_Reponse"
R6. Message with messageSort=synchCall from E2 to E9 "7:SubscribeToEvents_Request"
R7. Message with messageSort=reply from E9 to E2 "8:SubscribedOk_Response"
R8. Message with messageSort=synchCall from E2 to E9 "8:UnsubscribeFromEvents_Request"
R9. Message with messageSort=reply from E9 to E2 "9:UnsubscribeOk_Response"
