Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 8 hubungan.
Judul: uc utilisateur

Elemen:
E1. Package "Gérer les supports de cours"
E2. UseCase "Add/Sup/Modif/Finaliser" (di dalam E1)
E3. UseCase "Affecter aux promotions" (di dalam E1)
E4. Package "Apprendre"
E5. UseCase "Voir un cours" (di dalam E4)
E6. UseCase "S'exercer" (di dalam E4)
E7. UseCase "Dialoguer" (di dalam E4)
E8. Package "Fonctions"
E9. UseCase "Se (dé)connecter" (di dalam E8)
E10. UseCase "Gérer son profil" (di dalam E8)
E11. Actor "user"
E12. Actor "Student"
E13. Actor "teacher"
E14. Actor "admin"
E15. Package "Gestion promotions"
E16. UseCase "Affecter aux promotions" (di dalam E15)
E17. Package "Gestion des droits"
E18. UseCase "Roles" (di dalam E17)
E19. UseCase "Blockages" (di dalam E17)

Hubungan:
R1. Generalization dari E14 ke E13
R2. Generalization dari E13 ke E12
R3. Generalization dari E12 ke E11
R4. Usage dari E11 ke E8
R5. Usage dari E13 ke E1
R6. Usage dari E11 ke E4
R7. Usage dari E14 ke E15
R8. Usage dari E14 ke E17
