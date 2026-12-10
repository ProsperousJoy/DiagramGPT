Draw the following UML diagram in UML XMI. It has 11 elements and 13 relationships.
Title: DBDiagram

Elements:
E1. Class "BJ_USERS"
E2. Class "BJ_SUBSCRIPTIONS"
E3. Class "BJ_CATEGORIES"
E4. Class "BJ_SUBSCRIPTION_TO_CATEGORY"
E5. Class "BJ_ARTICLES"
E6. Class "BJ_USER_SUBSCRIPTIONS_HIERARCHY"
E7. Class "BJ_USER_SUBSCRIPTIONS"
E8. Class "BJ_USER_ARTICLE_READ_RANGES"
E9. Class "BJ_USER_ARTICLE_RATINGS"
E10. Class "BJ_USER_FAVORITE_HIERARCHY"
E11. Class "BJ_USER_FAVORITE_ARTICLES"

Relationships:
R1. Association from ? to ? "subscriptionId"
R2. Association from ? to ? "categoryId"
R3. Association from ? to ? "subscriptionId"
R4. Association from ? to ? "userSubscriptionId"
R5. Association from ? to ? "startArticeId to articleId"
R6. Association from ? to ? "endArticeId to articleId"
R7. Association from ? to ? "articleId"
R8. Association from ? to ? "userSubscriptionId"
R9. Association from ? to ? "userFolderId"
R10. Association from ? to ? "userFavroriteFolderId"
R11. Association from ? to ? "articleId"
R12. Association from ? to ? "userFolderId"
R13. Association from ? to ? "userFavoriteFolderId"
