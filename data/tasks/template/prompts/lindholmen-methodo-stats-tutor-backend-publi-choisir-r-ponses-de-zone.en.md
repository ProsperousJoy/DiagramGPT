Draw the following UML diagram in UML XMI. It has 5 elements and 4 relationships.
Title: publi : Choisir réponses de zone

Elements:
E1. Interaction "Choisir des réponses de zones"
E2. Lifeline "Teacher" (inside E1)
E3. Lifeline "System" (inside E1)
E4. CombinedFragment "CombinedFragment" (inside E1)
E5. InteractionOperand "InteractionOperand" (inside E4)

Relationships:
R1. Message with messageSort=asynchCall from E2 to ? "Valider/annuler la zone"
R2. Message with messageSort=asynchCall from E2 to E3 "Selectionner une zone"
R3. Message with messageSort=asynchCall from E2 to E3 "Définir Vrai/faux"
R4. Message with messageSort=asynchCall from E2 to E3 "Définir Clair/vague"
