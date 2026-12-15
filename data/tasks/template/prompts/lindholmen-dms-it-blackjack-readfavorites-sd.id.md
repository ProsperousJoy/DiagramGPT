Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 14 elemen dan 9 hubungan.
Judul: ReadFavorites_SD

Elemen:
E1. Interaction "ReadFavorites_SD"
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
R1. Message dengan messageSort=reply dari E9 ke E2 "2:FavoritesTree_Reponse"
R2. Message dengan messageSort=synchCall dari E2 ke E9 "1:GetFavoritesTree_Request"
R3. Message dengan messageSort=reply dari E9 ke E2 "4:FavoritesFolderContent_Reponse"
R4. Message dengan messageSort=synchCall dari E2 ke E9 "5:GetFavoritesFolderContentRange_Request"
R5. Message dengan messageSort=reply dari E9 ke E2 "6:FavoritesContent_Reponse"
R6. Message dengan messageSort=synchCall dari E2 ke E9 "7:SubscribeToEvents_Request"
R7. Message dengan messageSort=reply dari E9 ke E2 "8:SubscribedOk_Response"
R8. Message dengan messageSort=synchCall dari E2 ke E9 "8:UnsubscribeFromEvents_Request"
R9. Message dengan messageSort=reply dari E9 ke E2 "9:UnsubscribeOk_Response"
