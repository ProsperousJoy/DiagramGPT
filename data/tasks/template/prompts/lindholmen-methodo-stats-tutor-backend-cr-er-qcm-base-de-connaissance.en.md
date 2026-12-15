Draw the following UML diagram in UML XMI. It has 6 elements and 5 relationships.
Title: Créer QCM base de connaissance

Elements:
E1. Interaction "Créer QCM base de connaissance"
E2. Lifeline "Teacher" (inside E1)
E3. Lifeline "System" (inside E1)
E4. InteractionUse "InteractionUse" (inside E6)
E5. CombinedFragment "CombinedFragment" (inside E1)
E6. InteractionOperand "InteractionOperand" (inside E5)

Relationships:
R1. Message with messageSort=asynchCall from ? to ? "Écrire regle SWRL"
R2. Message with messageSort=asynchCall from ? to ? "Afficher les label des résultats"
R3. Message with messageSort=asynchCall from ? to ? "Valider/annuler la regle"
R4. Message with messageSort=asynchCall from ? to ? "Définir VRAI/FAUX"
R5. Message with messageSort=asynchCall from ? to ? "Valider/annuler le QCM"
