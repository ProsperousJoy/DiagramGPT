Draw the following UML diagram in UML XMI. It has 13 elements and 8 relationships.
Title: Se Battre - Nominal

Elements:
E1. Interaction "résurection - nominal"
E2. Lifeline (no label) (inside E1)
E3. Lifeline "JS.client" (inside E1)
E4. ActionExecutionSpecification "MAJ_pos_GPS(client)" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec1" (inside E1)
E6. ActionExecutionSpecification "ActionExecSpec3" (inside E1)
E7. Lifeline "Serveur" (inside E1)
E8. ActionExecutionSpecification "ActionExecSpec" (inside E1)
E9. Lifeline "clientCo" (inside E1)
E10. ActionExecutionSpecification "ActionExecSpec0" (inside E1)
E11. ActionExecutionSpecification "ActionExecSpec2" (inside E1)
E12. Lifeline "Battle" (inside E1)
E13. ActionExecutionSpecification "Constructeur" (inside E1)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E3 "updatePos( position )"
R2. Message with messageSort=asynchCall from E3 to E7 "{ object: "updates", pos: [0, 0] }"
R3. Message with messageSort=asynchCall from E9 to E3 "{ object: "startBattle", against: "j2" }"
R4. Message with messageSort=createMessage from E7 to E12 "new Battle"
R5. Message with messageSort=synchCall from E7 to E12 "new Battle(self, client2)"
R6. Message with messageSort=synchCall from E12 to E9 "setStatus( "Battle" )"
R7. Message with messageSort=synchCall from E12 to E9 "send( { object: "startBattle", against: "j2" } )"
R8. Message with messageSort=asynchCall from E2 to E3 ""ciseau""
