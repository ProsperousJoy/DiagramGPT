Draw the following UML diagram in UML XMI. It has 8 elements and 3 relationships.
Title: Tenter la question

Elements:
E1. Interaction "Tenter la question"
E2. Lifeline "User" (inside E1)
E3. Lifeline "System" (inside E1)
E4. CombinedFragment "CombinedFragment" (inside E1)
E5. InteractionOperand "InteractionOperand" (inside E4)
E6. InteractionUse "InteractionUse" (inside E5)
E7. InteractionOperand "InteractionOperand0" (inside E4)
E8. InteractionUse "InteractionUse" (inside E7)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E3 "Valider sa réponse"
R2. Message with messageSort=asynchCall from E2 to E3 "Demander ou pas de l'aide"
R3. Message with messageSort=asynchCall from E3 to E2 "Donner la note + correction"
