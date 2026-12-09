Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 36 elemen dan 41 hubungan.
Judul: Default View

Elemen:
E1. Container "Credential Services"
E2. Container "Sign in Canada - Acceptance Platform"
E3. ApplicationComponent "GCKey" (di dalam E1)
E4. ApplicationComponent "Acceptance Framework" (di dalam E2)
E5. ApplicationComponent "CBS" (di dalam E1)
E6. AndJunction "Junction"
E7. ApplicationService "Authentication" (di dalam E2)
E8. ApplicationService "Logout Propagation" (di dalam E2)
E9. ApplicationComponent "2nd Factor" (di dalam E1)
E10. ApplicationInterface "Login API" (di dalam E2)
E11. ApplicationInterface "Logout API" (di dalam E2)
E12. ApplicationService "Switch Credential" (di dalam E2)
E13. ApplicationInterface "UI" (di dalam E2)
E14. BusinessActor "User"
E15. AndJunction "Junction" (di dalam E2)
E16. ApplicationService "Chooser" (di dalam E2)
E17. ApplicationService "OIDC RP Single Sign-On" (di dalam E2)
E18. ApplicationService "Cacheing" (di dalam E2)
E19. ApplicationInterface "OpenID Connect" (di dalam E2)
E20. ApplicationComponent "OpenID Provider" (di dalam E2)
E21. ApplicationInterface "MBP" (di dalam E2)
E22. Container "Relying Parties"
E23. AndJunction "Junction" (di dalam E2)
E24. AndJunction "Junction" (di dalam E2)
E25. ApplicationService "OIDC RP Single Logout" (di dalam E2)
E26. ApplicationService "Persistence" (di dalam E2)
E27. ApplicationComponent "NoSQL Database" (di dalam E2)
E28. ApplicationComponent "SAML RP" (di dalam E22)
E29. ApplicationService "SAML RP Single Sign-On" (di dalam E2)
E30. ApplicationComponent "OIDC RP" (di dalam E22)
E31. ApplicationInterface "SAML" (di dalam E2)
E32. ApplicationComponent "SAML IDP" (di dalam E2)
E33. ApplicationInterface "N1QL" (di dalam E2)
E34. ApplicationService "Query" (di dalam E2)
E35. AndJunction "Junction" (di dalam E2)
E36. ApplicationService "SAML RP Single Logout" (di dalam E2)

Hubungan:
R1. Assignment dari E24 ke E26
R2. Assignment dari E24 ke E18
R3. Assignment dari E23 ke E17
R4. Assignment dari E23 ke E25
R5. Realization dari E27 ke E34
R6. Realization dari E27 ke E26
R7. Realization dari E27 ke E18
R8. Assignment dari E33 ke E34
R9. Serving dari E33 ke E32
R10. Serving dari E33 ke E20
R11. Assignment dari E31 ke E35
R12. Serving dari E31 ke E30
R13. Realization dari E20 ke E17
R14. Realization dari E20 ke E25
R15. Realization dari E20 ke E15
R16. Realization dari E32 ke E29
R17. Realization dari E32 ke E36
R18. Assignment dari E21 ke E24
R19. Serving dari E21 ke E4
R20. Serving dari E21 ke E20
R21. Serving dari E21 ke E32
R22. Assignment dari E19 ke E23
R23. Serving dari E19 ke E28
R24. Serving dari E19 ke E32
R25. Assignment dari E35 ke E29
R26. Assignment dari E35 ke E36
R27. Assignment dari E11 ke E8
R28. Serving dari E11 ke E20
R29. Assignment dari E10 ke E7
R30. Serving dari E10 ke E20
R31. Realization dari E4 ke E8
R32. Realization dari E4 ke E7
R33. Realization dari E15 ke E12
R34. Realization dari E15 ke E16
R35. Assignment dari E13 ke E12
R36. Assignment dari E13 ke E16
R37. Serving dari E13 ke E14
R38. Serving dari E3 ke E6
R39. Serving dari E5 ke E6
R40. Serving dari E9 ke E6
R41. Serving dari E6 ke E4
