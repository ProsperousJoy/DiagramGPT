Draw the following UML diagram in UML XMI. It has 6 elements and 3 relationships.
Title: sd verif connection

Elements:
E1. Interaction "Traiter la connection"
E2. Lifeline "System" (inside E1)
E3. Lifeline "BDD" (inside E1)
E4. Lifeline "USER" (inside E1)
E5. InteractionUse "InteractionUse" (inside E1)
E6. InteractionUse "Déconnecter User" (inside E1)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E3 "valid info connection"
R2. Message with messageSort=asynchCall from E2 to E2 "détruireSession()"
R3. Message with messageSort=asynchCall from E2 to E4 "rediriger vers accueil"
