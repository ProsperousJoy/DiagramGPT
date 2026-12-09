Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 13 hubungan.
Judul: DBDiagram

Elemen:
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

Hubungan:
R1. Association dari ? ke ? "subscriptionId"
R2. Association dari ? ke ? "categoryId"
R3. Association dari ? ke ? "subscriptionId"
R4. Association dari ? ke ? "userSubscriptionId"
R5. Association dari ? ke ? "startArticeId to articleId"
R6. Association dari ? ke ? "endArticeId to articleId"
R7. Association dari ? ke ? "articleId"
R8. Association dari ? ke ? "userSubscriptionId"
R9. Association dari ? ke ? "userFolderId"
R10. Association dari ? ke ? "userFavroriteFolderId"
R11. Association dari ? ke ? "articleId"
R12. Association dari ? ke ? "userFolderId"
R13. Association dari ? ke ? "userFavoriteFolderId"
