Draw the following UML diagram in UML XMI. It has 11 elements and 6 relationships.
Title: Capture - Nominal

Elements:
E1. Interaction "Capture - Nominal"
E2. Lifeline (no label) (inside E1)
E3. Lifeline "Zone" (inside E1)
E4. Lifeline "ScreenMap" (inside E1)
E5. Lifeline "Client" (inside E1)
E6. Lifeline "Server" (inside E1)
E7. ActionExecutionSpecification "ActionExecSpec23" (inside E1)
E8. Lifeline "Player" (inside E1)
E9. ActionExecutionSpecification "ActionExecSpec22" (inside E1)
E10. Lifeline "Zone3" (inside E1)
E11. ActionExecutionSpecification "ActionExecSpec24" (inside E1)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E5 "updatePos()"
R2. Message with messageSort=asynchCall from E5 to E8 "envoie du JSON de la position"
R3. Message with messageSort=synchCall from E8 to E6 "getZones()"
R4. Message with messageSort=reply from E6 to E8 "zones"
R5. Message with messageSort=synchCall from E8 to E10 "getID()"
R6. Message with messageSort=reply from E10 to E8 "3"
