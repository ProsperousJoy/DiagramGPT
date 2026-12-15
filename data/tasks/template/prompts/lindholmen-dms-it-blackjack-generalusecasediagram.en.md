Draw the following UML diagram in UML XMI. It has 15 elements and 14 relationships.
Title: GeneralUseCaseDiagram

Elements:
E1. Actor "User"
E2. UseCase "Login to system"
E3. UseCase "Register new user"
E4. UseCase "Manage subscriptions"
E5. UseCase "Read subsriptions"
E6. UseCase "Read favourites"
E7. UseCase "Create subscription from scratch"
E8. UseCase "Join to existing subscription"
E9. UseCase "Change subscription hierarchy"
E10. UseCase "Mark particular arctcle as read/unread"
E11. UseCase "Mark whole subscription as read"
E12. UseCase "Push article to favorites"
E13. UseCase "Change favorites hierarchy"
E14. UseCase "Add/Remove favorites hierarchy folder"
E15. UseCase "Create/Remove subscription folder"

Relationships:
R1. Association from E1 to E2 "A user login to system"
R2. Association from E1 to E3 "A user register new user"
R3. Association from E1 to E4 "A user manage subscriptions"
R4. Association from E1 to E5 "A user read subsriptions"
R5. Association from E1 to E6 "A user manage favourite lists"
R6. Generalization from E7 to E4
R7. Generalization from E8 to E4
R8. Generalization from E9 to E4
R9. Generalization from E10 to E5
R10. Generalization from E11 to E5
R11. Generalization from E12 to E5
R12. Generalization from E14 to E6
R13. Generalization from E13 to E6
R14. Generalization from E15 to E4
