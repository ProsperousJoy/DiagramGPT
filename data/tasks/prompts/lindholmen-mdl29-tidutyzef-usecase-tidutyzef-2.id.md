Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 14 elemen dan 20 hubungan.
Judul: UseCase_tidutyzef

Elemen:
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

Hubungan:
R1. Association dari E1 ke E2
R2. Association dari E1 ke E3
R3. Extend dari E5 ke E2
R4. Include dari E2 ke E4
R5. Association dari E1 ke E6
R6. Include dari E6 ke E2
R7. Extend dari E7 ke E6
R8. Include dari E8 ke E6
R9. Include dari E9 ke E8
R10. Extend dari E10 ke E9
R11. Include dari E10 ke E8
R12. Include dari E11 ke E8
R13. Extend dari E8 ke E12
R14. Include dari E13 ke E12
R15. Extend dari E13 ke E14
R16. Include dari E14 ke E2
R17. Association dari E1 ke E4
R18. Association dari E8 ke E1
R19. Association dari E10 ke E1
R20. Extend dari E9 ke E11
