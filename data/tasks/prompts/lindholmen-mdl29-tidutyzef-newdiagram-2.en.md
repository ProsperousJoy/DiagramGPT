Draw the following UML diagram in UML XMI. It has 24 elements and 20 relationships.
Title: NewDiagram

Elements:
E1. Package "client"
E2. Class "ClientJoueur" (inside E1)
E3. Class "Client" (inside E1)
E4. Class "Zone" (inside E1)
E5. Class "ErrorLog" (inside E1)
E6. Class "ZoneRegen" (inside E1)
E7. Class "ZoneTeam" (inside E1)
E8. Class "ClientAdmin" (inside E1)
E9. Class "Player" (inside E1)
E10. Class "SwitchScreen" (inside E1)
E11. Class "Screen" (inside E1)
E12. Class "ScreenAdmin" (inside E1)
E13. Class "ScreenConnection" (inside E1)
E14. Class "ScreenLog" (inside E1)
E15. Class "ScreenMap" (inside E1)
E16. Package "Serveur"
E17. Class "Serveur" (inside E16)
E18. Class "ClientConnection" (inside E16)
E19. Class "Parametre" (inside E16)
E20. Class "BattleSupervisor" (inside E16)
E21. Class "Player" (inside E16)
E22. Class "Zone" (inside E16)
E23. Class "ZoneRegen" (inside E16)
E24. Class "ZoneTeam" (inside E16)

Relationships:
R1. Generalization from E2 to E3
R2. Association with aggregation=shared from E3 to E4 "client_zone_0"
R3. Association with aggregation=shared from E3 to E5 "client_errorLog_0"
R4. Generalization from E7 to E4
R5. Generalization from E6 to E4
R6. Generalization from E8 to E3
R7. Association with aggregation=shared from E3 to E9 "client_player_0"
R8. Association with aggregation=shared from E3 to E10 "client_switchScreen_0"
R9. Association with aggregation=shared from E10 to E11 "switchScreen_screen_0"
R10. Generalization from E12 to E11
R11. Generalization from E13 to E11
R12. Generalization from E14 to E11
R13. Generalization from E15 to E11
R14. Generalization from E23 to E22
R15. Generalization from E24 to E22
R16. Association with aggregation=shared from E17 to E19 "serveur_parametre_0"
R17. Association with aggregation=shared from E17 to E18 "serveur_clientConnection_0"
R18. Association with aggregation=shared from E18 to E21 "clientConnection_play_0"
R19. Association with aggregation=shared from E18 to E22 "clientConnection_zone_0"
R20. Association with aggregation=shared from E17 to E20 "serveur_battleSupervisor_0"
