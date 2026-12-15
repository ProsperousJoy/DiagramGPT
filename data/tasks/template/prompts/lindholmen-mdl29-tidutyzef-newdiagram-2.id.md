Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 24 elemen dan 20 hubungan.
Judul: NewDiagram

Elemen:
E1. Package "client"
E2. Class "ClientJoueur" (di dalam E1)
E3. Class "Client" (di dalam E1)
E4. Class "Zone" (di dalam E1)
E5. Class "ErrorLog" (di dalam E1)
E6. Class "ZoneRegen" (di dalam E1)
E7. Class "ZoneTeam" (di dalam E1)
E8. Class "ClientAdmin" (di dalam E1)
E9. Class "Player" (di dalam E1)
E10. Class "SwitchScreen" (di dalam E1)
E11. Class "Screen" (di dalam E1)
E12. Class "ScreenAdmin" (di dalam E1)
E13. Class "ScreenConnection" (di dalam E1)
E14. Class "ScreenLog" (di dalam E1)
E15. Class "ScreenMap" (di dalam E1)
E16. Package "Serveur"
E17. Class "Serveur" (di dalam E16)
E18. Class "ClientConnection" (di dalam E16)
E19. Class "Parametre" (di dalam E16)
E20. Class "BattleSupervisor" (di dalam E16)
E21. Class "Player" (di dalam E16)
E22. Class "Zone" (di dalam E16)
E23. Class "ZoneRegen" (di dalam E16)
E24. Class "ZoneTeam" (di dalam E16)

Hubungan:
R1. Generalization dari E2 ke E3
R2. Association dengan aggregation=shared dari E3 ke E4 "client_zone_0"
R3. Association dengan aggregation=shared dari E3 ke E5 "client_errorLog_0"
R4. Generalization dari E7 ke E4
R5. Generalization dari E6 ke E4
R6. Generalization dari E8 ke E3
R7. Association dengan aggregation=shared dari E3 ke E9 "client_player_0"
R8. Association dengan aggregation=shared dari E3 ke E10 "client_switchScreen_0"
R9. Association dengan aggregation=shared dari E10 ke E11 "switchScreen_screen_0"
R10. Generalization dari E12 ke E11
R11. Generalization dari E13 ke E11
R12. Generalization dari E14 ke E11
R13. Generalization dari E15 ke E11
R14. Generalization dari E23 ke E22
R15. Generalization dari E24 ke E22
R16. Association dengan aggregation=shared dari E17 ke E19 "serveur_parametre_0"
R17. Association dengan aggregation=shared dari E17 ke E18 "serveur_clientConnection_0"
R18. Association dengan aggregation=shared dari E18 ke E21 "clientConnection_play_0"
R19. Association dengan aggregation=shared dari E18 ke E22 "clientConnection_zone_0"
R20. Association dengan aggregation=shared dari E17 ke E20 "serveur_battleSupervisor_0"
