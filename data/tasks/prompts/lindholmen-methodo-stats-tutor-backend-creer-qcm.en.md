Draw the following UML diagram in UML XMI. It has 9 elements and 7 relationships.
Title: Creer QCM

Elements:
E1. Interaction "Créer QCM"
E2. Lifeline "Teacher" (inside E1)
E3. Lifeline "System" (inside E1)
E4. CombinedFragment "CombinedFragment" (inside E1)
E5. InteractionOperand "InteractionOperand" (inside E4)
E6. InteractionUse "InteractionUse" (inside E5)
E7. InteractionOperand "InteractionOperand0" (inside E4)
E8. CombinedFragment "CombinedFragment0" (inside E1)
E9. InteractionOperand "InteractionOperand" (inside E8)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E3 "Ajouter un libellé = "choix""
R2. Message with messageSort=asynchCall from E2 to E3 "Définir si VRAI/FAUX"
R3. Message with messageSort=asynchCall from E2 to E3 "Écrire une regle SWRL OU selectionner les concepts dans l'arbo"
R4. Message with messageSort=asynchCall from E3 to E2 "Affiche les labels des résultats = "choix""
R5. Message with messageSort=asynchCall from E2 to E3 "Valider ou annuler"
R6. Message with messageSort=asynchCall from E2 to E3 "Ajouter un message d'aide au "choix""
R7. Message with messageSort=asynchCall from E2 to E3 "Définir VRAI/FAUX"
