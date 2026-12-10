Draw the following UML diagram in UML XMI. It has 24 elements and 18 relationships.
Title: Capture - Nominal

Elements:
E1. Interaction "résurection - nominal"
E2. Lifeline (no label) (inside E1)
E3. Lifeline "Zone" (inside E1)
E4. ActionExecutionSpecification "ActionExecSpec34" (inside E1)
E5. ActionExecutionSpecification "ActionExecSpec37" (inside E1)
E6. Lifeline "ScreenMap" (inside E1)
E7. ActionExecutionSpecification "ActionExecSpec32" (inside E1)
E8. ActionExecutionSpecification "ActionExecSpec33" (inside E1)
E9. ActionExecutionSpecification "ActionExecSpec36" (inside E1)
E10. Lifeline "Client" (inside E1)
E11. ActionExecutionSpecification "ActionExecSpec31" (inside E1)
E12. ActionExecutionSpecification "ActionExecSpec35" (inside E1)
E13. Lifeline "Server" (inside E1)
E14. ActionExecutionSpecification "ActionExecSpec23" (inside E1)
E15. ActionExecutionSpecification "ActionExecSpec25" (inside E1)
E16. ActionExecutionSpecification "ActionExecSpec28" (inside E1)
E17. Lifeline "Player" (inside E1)
E18. ActionExecutionSpecification "ActionExecSpec26" (inside E1)
E19. ActionExecutionSpecification "ActionExecSpec22" (inside E1)
E20. ActionExecutionSpecification "ActionExecSpec30" (inside E1)
E21. Lifeline "Zone3" (inside E1)
E22. ActionExecutionSpecification "ActionExecSpec24" (inside E1)
E23. ActionExecutionSpecification "ActionExecSpec27" (inside E1)
E24. ActionExecutionSpecification "ActionExecSpec29" (inside E1)

Relationships:
R1. Message with messageSort=asynchCall from E2 to E10 "updatePos()"
R2. Message with messageSort=asynchCall from E10 to E17 "envoie du JSON de la position"
R3. Message with messageSort=synchCall from E17 to E13 "getZones()"
R4. Message with messageSort=reply from E13 to E17 "zones"
R5. Message with messageSort=synchCall from E17 to E21 "getID()"
R6. Message with messageSort=reply from E21 to E17 "3"
R7. Message with messageSort=asynchCall from E17 to E13 "send2all"
R8. Message with messageSort=asynchCall from E13 to E17 "Send(y)"
R9. Message with messageSort=asynchCall from E17 to E21 "AddEnnemy2Radius(self)"
R10. Message with messageSort=asynchCall from E21 to E13 "Send2All()"
R11. Message with messageSort=asynchCall from E13 to E17 "send(z)"
R12. Message with messageSort=asynchCall from E17 to E10 "send(y)"
R13. Message with messageSort=asynchCall from E10 to E6 "debutCaptureZone()"
R14. Message with messageSort=reply from E6 to E6 ""Notif""
R15. Message with messageSort=asynchCall from E6 to E3 "clignotant()"
R16. Message with messageSort=asynchCall from E17 to E10 "send(z)"
R17. Message with messageSort=asynchCall from E10 to E6 "finCaptureZone()"
R18. Message with messageSort=asynchCall from E6 to E3 "Zone.setTeam()"
