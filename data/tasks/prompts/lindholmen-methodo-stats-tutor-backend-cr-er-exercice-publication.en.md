Draw the following UML diagram in UML XMI. It has 11 elements and 3 relationships.
Title: Créer exercice publication

Elements:
E1. Interaction "Creer un exercice de publication"
E2. Lifeline "Teacher" (inside E1)
E3. Lifeline "System" (inside E1)
E4. InteractionUse "InteractionUse" (inside E1)
E5. InteractionUse "InteractionUse0" (inside E1)
E6. CombinedFragment "CombinedFragment" (inside E1)
E7. InteractionOperand "InteractionOperand" (inside E6)
E8. InteractionUse "InteractionUse1" (inside E1)
E9. InteractionUse "InteractionUse2" (inside E11)
E10. CombinedFragment "CombinedFragment0" (inside E1)
E11. InteractionOperand "InteractionOperand" (inside E10)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E3 "Choix parmi la liste de publication"
R2. Message with messageSort=asynchCall from E2 to E3 "Valider/Annuler l'exercice"
R3. Message with messageSort=asynchCall from E2 to E3 "Finaliser l'exercice"
