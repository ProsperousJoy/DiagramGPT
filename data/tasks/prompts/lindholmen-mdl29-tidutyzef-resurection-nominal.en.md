Draw the following UML diagram in UML XMI. It has 16 elements and 11 relationships.
Title: resurection - Nominal

Elements:
E1. Interaction "résurection - nominal"
E2. Lifeline (no label) (inside E1)
E3. Lifeline "ScreenMap" (inside E1)
E4. ActionExecutionSpecification "ActionExecSpec54" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec57" (inside E1)
E6. Lifeline "Client" (inside E1)
E7. ActionExecutionSpecification "ActionExecSpec49" (inside E1)
E8. ActionExecutionSpecification "ActionExecSpec53" (inside E1)
E9. ActionExecutionSpecification "ActionExecSpec56" (inside E1)
E10. Lifeline "Player" (inside E1)
E11. ActionExecutionSpecification "ActionExecSpec50" (inside E1)
E12. ActionExecutionSpecification "ActionExecSpec52" (inside E1)
E13. ActionExecutionSpecification "ActionExecSpec55" (inside E1)
E14. Lifeline "zone team" (inside E1)
E15. ActionExecutionSpecification "ActionExecSpec51" (inside E1)
E16. DurationConstraint "DurationConstraint" (inside E1)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E6 "updatePos()"
R2. Message with messageSort=asynchCall from E6 to E10 "send(x)"
R3. Message with messageSort=asynchCall from E10 to E14 "userAddToRadius"
R4. Message with messageSort=asynchCall from E14 to E10 "send(y)"
R5. Message with messageSort=asynchCall from E10 to E6 "send(y)"
R6. Message with messageSort=asynchCall from E6 to E3 "startRegen()"
R7. Message with messageSort=asynchCall from E3 to E2 ""Affichage compte à rebour""
R8. Message with messageSort=asynchCall from E14 to E10 "send(z)"
R9. Message with messageSort=asynchCall from E10 to E6 "send(z)"
R10. Message with messageSort=asynchCall from E6 to E3 "endRegen()"
R11. Message with messageSort=asynchCall from E3 to E2 ""You are alive""
