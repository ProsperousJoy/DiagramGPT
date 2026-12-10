Draw the following UML diagram in UML XMI. It has 13 elements and 12 relationships.
Title: Action

Elements:
E1. Class "Action"
E2. Class "AfficherEcran"
E3. Class "Affichage"
E4. Class "RafraichirElément"
E5. Class "Elément"
E6. Class "ExécuterScript"
E7. Class "ValeurCalculée"
E8. Class "Valeur"
E9. Class "Paramètre"
E10. Class "Script"
E11. Class "ScriptLocal"
E12. Class "ScriptGlobal"
E13. Class "Ecouteur"

Relationships:
R1. Generalization from E2 to E1
R2. Association with aggregation=shared from E2 to E3
R3. Association with aggregation=shared from E4 to E5
R4. Generalization from E4 to E1
R5. Generalization from E6 to E1
R6. Association with aggregation=shared from E6 to E7
R7. Association with aggregation=shared from E6 to E8
R8. Association with aggregation=composite from E10 to E9
R9. Association with aggregation=shared from E6 to E10
R10. Generalization from E11 to E10
R11. Generalization from E12 to E10
R12. Generalization from E13 to E11
