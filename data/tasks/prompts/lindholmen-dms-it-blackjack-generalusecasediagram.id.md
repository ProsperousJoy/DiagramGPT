Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 14 hubungan.
Judul: GeneralUseCaseDiagram

Elemen:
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

Hubungan:
R1. Association dari E1 ke E2 "A user login to system"
R2. Association dari E1 ke E3 "A user register new user"
R3. Association dari E1 ke E4 "A user manage subscriptions"
R4. Association dari E1 ke E5 "A user read subsriptions"
R5. Association dari E1 ke E6 "A user manage favourite lists"
R6. Generalization dari E7 ke E4
R7. Generalization dari E8 ke E4
R8. Generalization dari E9 ke E4
R9. Generalization dari E10 ke E5
R10. Generalization dari E11 ke E5
R11. Generalization dari E12 ke E5
R12. Generalization dari E14 ke E6
R13. Generalization dari E13 ke E6
R14. Generalization dari E15 ke E4
