Draw the following UML diagram in UML XMI. It has 119 elements and 44 relationships.
Title: AppClassDiagram

Elements:
E1. Class "AuthenticationEndpoint"
E2. Operation "doPost" (inside E1)
E3. Operation "doGet" (inside E1)
E4. Class "Subscription"
E5. Class "User"
E6. Operation "grantRole" (inside E5)
E7. Operation "revokeRole" (inside E5)
E8. Operation "getSubscriptionsProvider" (inside E5)
E9. Operation "getFavorites" (inside E5)
E10. Class "Article"
E11. Class "ProjectedSubscription"
E12. Class "ProjectedArticle"
E13. Operation "createFavoritesObject" (inside E12)
E14. Class "FavoritesProvider"
E15. Class "FavoritesElement"
E16. Class "FavoritesFolder"
E17. Class "FavoriteArticle"
E18. Class "ProjectedCatalogProvider"
E19. Class "ProjectedCatalogElement"
E20. Operation "markAsRead" (inside E19)
E21. Operation "markAsUnread" (inside E19)
E22. Class "SubscriptionCatalogProvider"
E23. Operation "truncateByDate" (inside E22)
E24. Operation "truncateByNumber" (inside E22)
E25. Operation "dropUnusedSubscriptions" (inside E22)
E26. Class "SubscriptionCatalogElement"
E27. Class "ProjectedFolder"
E28. Class "UserCatalogProvider"
E29. Operation "getUser" (inside E28)
E30. Operation "findUser" (inside E28)
E31. Operation "authenticateUser" (inside E28)
E32. Operation "createUser" (inside E28)
E33. Enumeration "UserRole"
E34. EnumerationLiteral "Admin" (inside E33)
E35. EnumerationLiteral "User" (inside E33)
E36. Interface "TreeElement"
E37. Interface "TreeProvider"
E38. Operation "deleteElement" (inside E37)
E39. Operation "createNewElement" (inside E37)
E40. Operation "moveElement" (inside E37)
E41. Operation "lookupElementById" (inside E37)
E42. Class "SubscriptionCategory"
E43. Class "InMemoryClientUserMap"
E44. Operation "registerAuthenticatedClient" (inside E43)
E45. Operation "findUserIdByClientId" (inside E43)
E46. Operation "findUserByCliendId" (inside E43)
E47. Class "UserCreationEndpoint"
E48. Operation "doGet" (inside E47)
E49. Operation "doPost" (inside E47)
E50. Class "UserController"
E51. Operation "authenticateUser" (inside E50)
E52. Operation "checkLoginAvailability" (inside E50)
E53. Operation "registerNewUser" (inside E50)
E54. Operation "validateNewUserRequest" (inside E50)
E55. Enumeration "UserStatus"
E56. EnumerationLiteral "Operational" (inside E55)
E57. EnumerationLiteral "Suspended" (inside E55)
E58. EnumerationLiteral "Banned" (inside E55)
E59. Class "SubscriptionTreeEndpoint"
E60. Operation "doGet" (inside E59)
E61. Operation "doPost" (inside E59)
E62. Class "SubscriptionTreeController"
E63. Operation "getTree" (inside E62)
E64. Operation "getSubscriptionContentRange" (inside E62)
E65. Operation "changeSubscriptionTreeElementReadAttr" (inside E62)
E66. Operation "createFolder" (inside E62)
E67. Operation "renameFolder" (inside E62)
E68. Operation "removeFolder" (inside E62)
E69. Operation "moveSubscriptionCatalogElement" (inside E62)
E70. Operation "joinExistingSubscription" (inside E62)
E71. Class "ArticleEnpoint"
E72. Operation "doPost" (inside E71)
E73. Class "ProjectedArticleController"
E74. Operation "changeArticleReadAttr" (inside E73)
E75. Operation "changeArticleRatingAttr" (inside E73)
E76. Operation "pushArticleToFavorites" (inside E73)
E77. Class "FavoritesTreeEndpoint"
E78. Operation "doGet" (inside E77)
E79. Operation "doPost" (inside E77)
E80. Class "FavoritesController"
E81. Operation "getFavoritesTree" (inside E80)
E82. Operation "getFavoritesContentRange" (inside E80)
E83. Operation "moveFavoritesElement" (inside E80)
E84. Operation "addFavoritesFolder" (inside E80)
E85. Operation "removeFavoritesFolder" (inside E80)
E86. Operation "renameFavoritesFolder" (inside E80)
E87. Class "SubscriptionCatalogEndpoint"
E88. Operation "doPost" (inside E87)
E89. Operation "doGet" (inside E87)
E90. Class "SubscriptionCatalogController"
E91. Operation "findSubscriptionByCriteria" (inside E90)
E92. Operation "createSubscription" (inside E90)
E93. Operation "shrinkSubscriptions" (inside E90)
E94. Operation "dropUnusedSubscriptions" (inside E90)
E95. Class "ModelEventBroadcaster"
E96. Operation "broadcastEvent" (inside E95)
E97. Operation "registerEventProcessor" (inside E95)
E98. Operation "unregisterEventProcessor" (inside E95)
E99. Interface "ModelEvent"
E100. Enumeration "ModelEventType"
E101. EnumerationLiteral "ElementCreate" (inside E100)
E102. EnumerationLiteral "ElementAttrChange" (inside E100)
E103. EnumerationLiteral "ElementMove" (inside E100)
E104. EnumerationLiteral "ElementDelete" (inside E100)
E105. EnumerationLiteral "ChildAdded" (inside E100)
E106. EnumerationLiteral "ChildDeleted" (inside E100)
E107. EnumerationLiteral "ChildAttrChanged" (inside E100)
E108. Class "BaseModelEvent"
E109. Class "ModelEventProcessor"
E110. Operation "pushEvent" (inside E109)
E111. Class "ControllerEventNotifier"
E112. Interface "Runnable"
E113. Class "ClientListenersRegistry"
E114. Operation "subscribeToEvents" (inside E113)
E115. Operation "unsubscribeFromEvents" (inside E113)
E116. Operation "notifyEvent" (inside E113)
E117. Class "ClientEventSubscriptionEndpoint"
E118. Operation "doPost" (inside E117)
E119. Operation "doGet" (inside E117)

Relationships:
R1. Usage from E5 to E33 "Set of roles"
R2. InterfaceRealization from E15 to E36 "Interface realization"
R3. Generalization from E16 to E15
R4. Generalization from E17 to E15
R5. InterfaceRealization from E14 to E37 "Interface realization"
R6. InterfaceRealization from E18 to E37 "Interface Realization"
R7. InterfaceRealization from E19 to E36 "Interface Realization"
R8. Generalization from E11 to E19
R9. Generalization from E27 to E19
R10. InterfaceRealization from E22 to E37 "Interface Realization"
R11. InterfaceRealization from E26 to E36 "Interface Realization"
R12. Generalization from E4 to E26
R13. Generalization from E10 to E26
R14. Usage from E12 to E10 "Uses"
R15. Usage from E4 to E42 "has a multiple categories"
R16. Generalization from E12 to E19
R17. Usage from E28 to E5 "uses"
R18. Usage from E5 to E55 "status"
R19. Usage from E5 to E15 "uses"
R20. Usage from E5 to E19 "uses"
R21. Usage from E50 to E43 "uses"
R22. Usage from E50 to E28 "uses"
R23. InformationFlow from E87 to E90 "InformationFlow1"
R24. InformationFlow from E1 to E50 "InformationFlow2"
R25. InformationFlow from E47 to E50 "InformationFlow3"
R26. InformationFlow from E59 to E62 "InformationFlow4"
R27. InformationFlow from E71 to E73 "InformationFlow5"
R28. InformationFlow from E77 to E80 "InformationFlow6"
R29. Usage from E62 to E28 "Usage1"
R30. Usage from E73 to E28 "Usage2"
R31. Usage from E80 to E28 "Usage3"
R32. Usage from E90 to E28 "Usage4"
R33. Usage from E99 to E100 "uses"
R34. InterfaceRealization from E108 to E99 "realization"
R35. Generalization from E111 to E109
R36. Usage from E95 to E108 "uses"
R37. Usage from E95 to E109 "uses"
R38. InterfaceRealization from E111 to E112 "Interface Realization"
R39. InformationFlow from E111 to E113 "InformationFlow8"
R40. InformationFlow from E113 to E117 "InformationFlow9"
R41. Usage from E117 to E113 "uses"
R42. InformationFlow from E14 to E95 "InformationFlow10"
R43. InformationFlow from E22 to E95 "InformationFlow11"
R44. InformationFlow from E18 to E95 "InformationFlow12"
