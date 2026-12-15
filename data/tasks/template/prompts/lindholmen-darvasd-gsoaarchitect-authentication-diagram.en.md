Draw the following UML diagram in UML XMI. It has 8 elements and 3 relationships.
Title: Authentication Diagram

Elements:
E1. Package "UserManager"
E2. UseCase "Register" (inside E1)
E3. Actor "User"
E4. Actor "Developer"
E5. Actor "Operator"
E6. UseCase "Log in" (inside E1)
E7. UseCase "Log out" (inside E1)
E8. UseCase "Authenticate" (inside E1)

Relationships:
R1. Association from ? to ? "A_user_log in"
R2. Association from ? to ? "A_user_log out"
R3. Association from ? to ? "A_user_register"
