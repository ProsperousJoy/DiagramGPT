Gambarlah diagram ArchiMate berikut dalam ArchiMate Model Exchange File Format. Diagram ini memiliki 35 elemen dan 35 hubungan.
Judul: Overzicht

Elemen:
E1. BusinessActor "Super admin"
E2. BusinessActor "SURFconextVerantwoordelijke"
E3. BusinessActor "manager"
E4. BusinessActor "Uitnodiger"
E5. BusinessActor "Gast"
E6. BusinessProcess "Beheren rolbeheerders"
E7. BusinessProcess "Beheren rollen"
E8. BusinessProcess "Beheren gasten"
E9. BusinessProcess "Stuur Uitnodiging"
E10. BusinessProcess "Accepteren uitnodiging"
E11. BusinessProcess "Inloggen"
E12. Container "SURF"
E13. Container "Instelling"
E14. ApplicationComponent "SURFconext" (di dalam E12)
E15. ApplicationComponent "SURFconext Invite" (di dalam E14)
E16. ApplicationComponent "webapplicatie" (di dalam E13)
E17. ApplicationService "SAML" (di dalam E14)
E18. ApplicationProcess "Afschermen applicatie" (di dalam E14)
E19. ApplicationComponent "Instellings Idenitity Provider"
E20. ApplicationComponent "Uitnodig portaal (SURF)" (di dalam E15)
E21. ApplicationComponent "Gasten portaal" (di dalam E15)
E22. ApplicationComponent "PDP" (di dalam E14)
E23. ApplicationComponent "Uitnodig-portaal (instelling)" (di dalam E13)
E24. ApplicationComponent "IDM" (di dalam E13)
E25. ApplicationInterface "REST service" (di dalam E15)
E26. ApplicationComponent "eduID" (di dalam E14)
E27. ApplicationComponent "Attribute Aggregation" (di dalam E14)
E28. ApplicationComponent "ESB" (di dalam E13)
E29. ApplicationComponent "Gasten applicatie backend" (di dalam E15)
E30. ApplicationComponent "eduroam Visotor Access"
E31. CommunicationNetwork "SURFNET netwerk"
E32. AndJunction "Junction"
E33. TechnologyCollaboration "Data center UMCU"
E34. TechnologyCollaboration "Data center NIKHEF"
E35. TechnologyCollaboration "Data center VANCIS"

Hubungan:
R1. Serving dari E22 ke E18
R2. Serving dari E17 ke E18
R3. Serving dari E27 ke E22
R4. Serving dari E18 ke E16
R5. Serving dari E26 ke E17
R6. Realization dari E29 ke E25
R7. Triggering dari E29 ke E28 "SCIM"
R8. Serving dari E29 ke E27 "VOOT"
R9. Triggering dari E29 ke E30 "eVa API"
R10. Serving dari E25 ke E20
R11. Serving dari E25 ke E23
R12. Serving dari E25 ke E21
R13. Serving dari E20 ke E7
R14. Serving dari E20 ke E8
R15. Serving dari E20 ke E6
R16. Serving dari E20 ke E9
R17. Serving dari E21 ke E10
R18. Triggering dari E24 ke E16
R19. Triggering dari E28 ke E24
R20. Association dari E2 ke E7
R21. Association dari E5 ke E10
R22. Association dari E5 ke E11
R23. Association dari E4 ke E8
R24. Association dari E11 ke E16
R25. Association dari E1 ke E6
R26. Association dari E34 ke E32
R27. Association dari E35 ke E32
R28. Association dari E33 ke E32
R29. Association dari E31 ke E32
R30. Serving dari E31 ke E14
R31. Serving dari E19 ke E17
R32. Association dari E9 ke E4
R33. Association dari E3 ke E8
R34. Association dari E3 ke E7
R35. Association dari E3 ke E9
