Draw the following UML diagram in UML XMI. It has 19 elements and 8 relationships.
Title: uc utilisateur

Elements:
E1. Package "Gérer les supports de cours"
E2. UseCase "Add/Sup/Modif/Finaliser" (inside E1)
E3. UseCase "Affecter aux promotions" (inside E1)
E4. Package "Apprendre"
E5. UseCase "Voir un cours" (inside E4)
E6. UseCase "S'exercer" (inside E4)
E7. UseCase "Dialoguer" (inside E4)
E8. Package "Fonctions"
E9. UseCase "Se (dé)connecter" (inside E8)
E10. UseCase "Gérer son profil" (inside E8)
E11. Actor "user"
E12. Actor "Student"
E13. Actor "teacher"
E14. Actor "admin"
E15. Package "Gestion promotions"
E16. UseCase "Affecter aux promotions" (inside E15)
E17. Package "Gestion des droits"
E18. UseCase "Roles" (inside E17)
E19. UseCase "Blockages" (inside E17)

Relationships:
R1. Generalization from E14 to E13
R2. Generalization from E13 to E12
R3. Generalization from E12 to E11
R4. Usage from E11 to E8
R5. Usage from E13 to E1
R6. Usage from E11 to E4
R7. Usage from E14 to E15
R8. Usage from E14 to E17
