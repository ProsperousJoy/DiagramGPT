Draw the following UML diagram in UML XMI. It has 14 elements and 20 relationships.
Title: UseCase_tidutyzef

Elements:
E1. Actor "Joueur"
E2. UseCase "Se connecter"
E3. UseCase "Modifier IP du serveur"
E4. UseCase "Editer son profil"
E5. UseCase "Erreur de connexion"
E6. UseCase "Attendre début partie"
E7. UseCase "Regarder liste des joueurs se connectant"
E8. UseCase "Jouer"
E9. UseCase "Se battre"
E10. UseCase "Rejoindre une zone de régen"
E11. UseCase "Conquérir une zone"
E12. UseCase "Finir la partie"
E13. UseCase "Consulter les scores"
E14. UseCase "Se déconnecter"

Relationships:
R1. Association from E1 to E2
R2. Association from E1 to E3
R3. Extend from E5 to E2
R4. Include from E2 to E4
R5. Association from E1 to E6
R6. Include from E6 to E2
R7. Extend from E7 to E6
R8. Include from E8 to E6
R9. Include from E9 to E8
R10. Extend from E10 to E9
R11. Include from E10 to E8
R12. Include from E11 to E8
R13. Extend from E8 to E12
R14. Include from E13 to E12
R15. Extend from E13 to E14
R16. Include from E14 to E2
R17. Association from E1 to E4
R18. Association from E8 to E1
R19. Association from E10 to E1
R20. Extend from E9 to E11
