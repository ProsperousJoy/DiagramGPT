Draw the following UML diagram in UML XMI. It has 5 elements and 4 relationships.
Title: Modifier IP - Nominal

Elements:
E1. Interaction "résurection - nominal"
E2. Lifeline "ScreenCo" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec4" (inside E1)
E4. ActionExecutionSpecification "ActionExecSpec5" (inside E1)
E5. Lifeline (no label) (inside E1)

Relationships:
R1. Message with messageSort=asynchCall from E5 to E2 "ShowIPServ()"
R2. Message with messageSort=reply from E2 to E5 ""Affichage du champ""
R3. Message with messageSort=asynchCall from E5 to E2 "HideIPServ()"
R4. Message with messageSort=reply from E2 to E5 ""Cachage du champ""
