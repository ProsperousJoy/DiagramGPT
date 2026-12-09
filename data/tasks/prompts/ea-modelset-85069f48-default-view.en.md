Draw the following ArchiMate diagram in ArchiMate Model Exchange File Format. It has 36 elements and 41 relationships.
Title: Default View

Elements:
E1. Container "Credential Services"
E2. Container "Sign in Canada - Acceptance Platform"
E3. ApplicationComponent "GCKey" (inside E1)
E4. ApplicationComponent "Acceptance Framework" (inside E2)
E5. ApplicationComponent "CBS" (inside E1)
E6. AndJunction "Junction"
E7. ApplicationService "Authentication" (inside E2)
E8. ApplicationService "Logout Propagation" (inside E2)
E9. ApplicationComponent "2nd Factor" (inside E1)
E10. ApplicationInterface "Login API" (inside E2)
E11. ApplicationInterface "Logout API" (inside E2)
E12. ApplicationService "Switch Credential" (inside E2)
E13. ApplicationInterface "UI" (inside E2)
E14. BusinessActor "User"
E15. AndJunction "Junction" (inside E2)
E16. ApplicationService "Chooser" (inside E2)
E17. ApplicationService "OIDC RP Single Sign-On" (inside E2)
E18. ApplicationService "Cacheing" (inside E2)
E19. ApplicationInterface "OpenID Connect" (inside E2)
E20. ApplicationComponent "OpenID Provider" (inside E2)
E21. ApplicationInterface "MBP" (inside E2)
E22. Container "Relying Parties"
E23. AndJunction "Junction" (inside E2)
E24. AndJunction "Junction" (inside E2)
E25. ApplicationService "OIDC RP Single Logout" (inside E2)
E26. ApplicationService "Persistence" (inside E2)
E27. ApplicationComponent "NoSQL Database" (inside E2)
E28. ApplicationComponent "SAML RP" (inside E22)
E29. ApplicationService "SAML RP Single Sign-On" (inside E2)
E30. ApplicationComponent "OIDC RP" (inside E22)
E31. ApplicationInterface "SAML" (inside E2)
E32. ApplicationComponent "SAML IDP" (inside E2)
E33. ApplicationInterface "N1QL" (inside E2)
E34. ApplicationService "Query" (inside E2)
E35. AndJunction "Junction" (inside E2)
E36. ApplicationService "SAML RP Single Logout" (inside E2)

Relationships:
R1. Assignment from E24 to E26
R2. Assignment from E24 to E18
R3. Assignment from E23 to E17
R4. Assignment from E23 to E25
R5. Realization from E27 to E34
R6. Realization from E27 to E26
R7. Realization from E27 to E18
R8. Assignment from E33 to E34
R9. Serving from E33 to E32
R10. Serving from E33 to E20
R11. Assignment from E31 to E35
R12. Serving from E31 to E30
R13. Realization from E20 to E17
R14. Realization from E20 to E25
R15. Realization from E20 to E15
R16. Realization from E32 to E29
R17. Realization from E32 to E36
R18. Assignment from E21 to E24
R19. Serving from E21 to E4
R20. Serving from E21 to E20
R21. Serving from E21 to E32
R22. Assignment from E19 to E23
R23. Serving from E19 to E28
R24. Serving from E19 to E32
R25. Assignment from E35 to E29
R26. Assignment from E35 to E36
R27. Assignment from E11 to E8
R28. Serving from E11 to E20
R29. Assignment from E10 to E7
R30. Serving from E10 to E20
R31. Realization from E4 to E8
R32. Realization from E4 to E7
R33. Realization from E15 to E12
R34. Realization from E15 to E16
R35. Assignment from E13 to E12
R36. Assignment from E13 to E16
R37. Serving from E13 to E14
R38. Serving from E3 to E6
R39. Serving from E5 to E6
R40. Serving from E9 to E6
R41. Serving from E6 to E4
