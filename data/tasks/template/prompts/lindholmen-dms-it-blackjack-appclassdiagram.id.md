Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 119 elemen dan 44 hubungan.
Judul: AppClassDiagram

Elemen:
E1. Class "AuthenticationEndpoint"
E2. Operation "doPost" (di dalam E1)
E3. Operation "doGet" (di dalam E1)
E4. Class "Subscription"
E5. Class "User"
E6. Operation "grantRole" (di dalam E5)
E7. Operation "revokeRole" (di dalam E5)
E8. Operation "getSubscriptionsProvider" (di dalam E5)
E9. Operation "getFavorites" (di dalam E5)
E10. Class "Article"
E11. Class "ProjectedSubscription"
E12. Class "ProjectedArticle"
E13. Operation "createFavoritesObject" (di dalam E12)
E14. Class "FavoritesProvider"
E15. Class "FavoritesElement"
E16. Class "FavoritesFolder"
E17. Class "FavoriteArticle"
E18. Class "ProjectedCatalogProvider"
E19. Class "ProjectedCatalogElement"
E20. Operation "markAsRead" (di dalam E19)
E21. Operation "markAsUnread" (di dalam E19)
E22. Class "SubscriptionCatalogProvider"
E23. Operation "truncateByDate" (di dalam E22)
E24. Operation "truncateByNumber" (di dalam E22)
E25. Operation "dropUnusedSubscriptions" (di dalam E22)
E26. Class "SubscriptionCatalogElement"
E27. Class "ProjectedFolder"
E28. Class "UserCatalogProvider"
E29. Operation "getUser" (di dalam E28)
E30. Operation "findUser" (di dalam E28)
E31. Operation "authenticateUser" (di dalam E28)
E32. Operation "createUser" (di dalam E28)
E33. Enumeration "UserRole"
E34. EnumerationLiteral "Admin" (di dalam E33)
E35. EnumerationLiteral "User" (di dalam E33)
E36. Interface "TreeElement"
E37. Interface "TreeProvider"
E38. Operation "deleteElement" (di dalam E37)
E39. Operation "createNewElement" (di dalam E37)
E40. Operation "moveElement" (di dalam E37)
E41. Operation "lookupElementById" (di dalam E37)
E42. Class "SubscriptionCategory"
E43. Class "InMemoryClientUserMap"
E44. Operation "registerAuthenticatedClient" (di dalam E43)
E45. Operation "findUserIdByClientId" (di dalam E43)
E46. Operation "findUserByCliendId" (di dalam E43)
E47. Class "UserCreationEndpoint"
E48. Operation "doGet" (di dalam E47)
E49. Operation "doPost" (di dalam E47)
E50. Class "UserController"
E51. Operation "authenticateUser" (di dalam E50)
E52. Operation "checkLoginAvailability" (di dalam E50)
E53. Operation "registerNewUser" (di dalam E50)
E54. Operation "validateNewUserRequest" (di dalam E50)
E55. Enumeration "UserStatus"
E56. EnumerationLiteral "Operational" (di dalam E55)
E57. EnumerationLiteral "Suspended" (di dalam E55)
E58. EnumerationLiteral "Banned" (di dalam E55)
E59. Class "SubscriptionTreeEndpoint"
E60. Operation "doGet" (di dalam E59)
E61. Operation "doPost" (di dalam E59)
E62. Class "SubscriptionTreeController"
E63. Operation "getTree" (di dalam E62)
E64. Operation "getSubscriptionContentRange" (di dalam E62)
E65. Operation "changeSubscriptionTreeElementReadAttr" (di dalam E62)
E66. Operation "createFolder" (di dalam E62)
E67. Operation "renameFolder" (di dalam E62)
E68. Operation "removeFolder" (di dalam E62)
E69. Operation "moveSubscriptionCatalogElement" (di dalam E62)
E70. Operation "joinExistingSubscription" (di dalam E62)
E71. Class "ArticleEnpoint"
E72. Operation "doPost" (di dalam E71)
E73. Class "ProjectedArticleController"
E74. Operation "changeArticleReadAttr" (di dalam E73)
E75. Operation "changeArticleRatingAttr" (di dalam E73)
E76. Operation "pushArticleToFavorites" (di dalam E73)
E77. Class "FavoritesTreeEndpoint"
E78. Operation "doGet" (di dalam E77)
E79. Operation "doPost" (di dalam E77)
E80. Class "FavoritesController"
E81. Operation "getFavoritesTree" (di dalam E80)
E82. Operation "getFavoritesContentRange" (di dalam E80)
E83. Operation "moveFavoritesElement" (di dalam E80)
E84. Operation "addFavoritesFolder" (di dalam E80)
E85. Operation "removeFavoritesFolder" (di dalam E80)
E86. Operation "renameFavoritesFolder" (di dalam E80)
E87. Class "SubscriptionCatalogEndpoint"
E88. Operation "doPost" (di dalam E87)
E89. Operation "doGet" (di dalam E87)
E90. Class "SubscriptionCatalogController"
E91. Operation "findSubscriptionByCriteria" (di dalam E90)
E92. Operation "createSubscription" (di dalam E90)
E93. Operation "shrinkSubscriptions" (di dalam E90)
E94. Operation "dropUnusedSubscriptions" (di dalam E90)
E95. Class "ModelEventBroadcaster"
E96. Operation "broadcastEvent" (di dalam E95)
E97. Operation "registerEventProcessor" (di dalam E95)
E98. Operation "unregisterEventProcessor" (di dalam E95)
E99. Interface "ModelEvent"
E100. Enumeration "ModelEventType"
E101. EnumerationLiteral "ElementCreate" (di dalam E100)
E102. EnumerationLiteral "ElementAttrChange" (di dalam E100)
E103. EnumerationLiteral "ElementMove" (di dalam E100)
E104. EnumerationLiteral "ElementDelete" (di dalam E100)
E105. EnumerationLiteral "ChildAdded" (di dalam E100)
E106. EnumerationLiteral "ChildDeleted" (di dalam E100)
E107. EnumerationLiteral "ChildAttrChanged" (di dalam E100)
E108. Class "BaseModelEvent"
E109. Class "ModelEventProcessor"
E110. Operation "pushEvent" (di dalam E109)
E111. Class "ControllerEventNotifier"
E112. Interface "Runnable"
E113. Class "ClientListenersRegistry"
E114. Operation "subscribeToEvents" (di dalam E113)
E115. Operation "unsubscribeFromEvents" (di dalam E113)
E116. Operation "notifyEvent" (di dalam E113)
E117. Class "ClientEventSubscriptionEndpoint"
E118. Operation "doPost" (di dalam E117)
E119. Operation "doGet" (di dalam E117)

Hubungan:
R1. Usage dari E5 ke E33 "Set of roles"
R2. InterfaceRealization dari E15 ke E36 "Interface realization"
R3. Generalization dari E16 ke E15
R4. Generalization dari E17 ke E15
R5. InterfaceRealization dari E14 ke E37 "Interface realization"
R6. InterfaceRealization dari E18 ke E37 "Interface Realization"
R7. InterfaceRealization dari E19 ke E36 "Interface Realization"
R8. Generalization dari E11 ke E19
R9. Generalization dari E27 ke E19
R10. InterfaceRealization dari E22 ke E37 "Interface Realization"
R11. InterfaceRealization dari E26 ke E36 "Interface Realization"
R12. Generalization dari E4 ke E26
R13. Generalization dari E10 ke E26
R14. Usage dari E12 ke E10 "Uses"
R15. Usage dari E4 ke E42 "has a multiple categories"
R16. Generalization dari E12 ke E19
R17. Usage dari E28 ke E5 "uses"
R18. Usage dari E5 ke E55 "status"
R19. Usage dari E5 ke E15 "uses"
R20. Usage dari E5 ke E19 "uses"
R21. Usage dari E50 ke E43 "uses"
R22. Usage dari E50 ke E28 "uses"
R23. InformationFlow dari E87 ke E90 "InformationFlow1"
R24. InformationFlow dari E1 ke E50 "InformationFlow2"
R25. InformationFlow dari E47 ke E50 "InformationFlow3"
R26. InformationFlow dari E59 ke E62 "InformationFlow4"
R27. InformationFlow dari E71 ke E73 "InformationFlow5"
R28. InformationFlow dari E77 ke E80 "InformationFlow6"
R29. Usage dari E62 ke E28 "Usage1"
R30. Usage dari E73 ke E28 "Usage2"
R31. Usage dari E80 ke E28 "Usage3"
R32. Usage dari E90 ke E28 "Usage4"
R33. Usage dari E99 ke E100 "uses"
R34. InterfaceRealization dari E108 ke E99 "realization"
R35. Generalization dari E111 ke E109
R36. Usage dari E95 ke E108 "uses"
R37. Usage dari E95 ke E109 "uses"
R38. InterfaceRealization dari E111 ke E112 "Interface Realization"
R39. InformationFlow dari E111 ke E113 "InformationFlow8"
R40. InformationFlow dari E113 ke E117 "InformationFlow9"
R41. Usage dari E117 ke E113 "uses"
R42. InformationFlow dari E14 ke E95 "InformationFlow10"
R43. InformationFlow dari E22 ke E95 "InformationFlow11"
R44. InformationFlow dari E18 ke E95 "InformationFlow12"
