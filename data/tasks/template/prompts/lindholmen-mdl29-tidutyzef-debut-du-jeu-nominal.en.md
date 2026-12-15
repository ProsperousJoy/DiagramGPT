Draw the following UML diagram in UML XMI. It has 23 elements and 13 relationships.
Title: Debut du jeu - Nominal

Elements:
E1. Interaction "résurection - nominal"
E2. Lifeline "ScreenMap" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec48" (inside E1)
E4. ActionExecutionSpecification "ActionExecSpec45" (inside E1)
E5. Lifeline "ScreenWait" (inside E1)
E6. ActionExecutionSpecification "ActionExecSpec47" (inside E1)
E7. Lifeline "ClientAdmin" (inside E1)
E8. ActionExecutionSpecification "ActionExecSpec38" (inside E1)
E9. Lifeline "Client J1" (inside E1)
E10. ActionExecutionSpecification "ActionExecSpec44" (inside E1)
E11. Lifeline "Server" (inside E1)
E12. ActionExecutionSpecification "ActionExecSpec42" (inside E1)
E13. Lifeline "Params" (inside E1)
E14. ActionExecutionSpecification "ActionExecSpec41" (inside E1)
E15. Lifeline "Player(Admin)" (inside E1)
E16. ActionExecutionSpecification "ActionExecSpec39" (inside E1)
E17. ActionExecutionSpecification "ActionExecSpec40" (inside E1)
E18. Lifeline "Player J1" (inside E1)
E19. ActionExecutionSpecification "ActionExecSpec43" (inside E1)
E20. Lifeline "Admin" (inside E1)
E21. Lifeline "switchScreen" (inside E1)
E22. ActionExecutionSpecification "ActionExecSpec46" (inside E1)
E23. Lifeline "zone" (inside E1)

Relationships:
R1. Message with messageSort=asynchCall from E20 to E7 "send({Object:"startGame"})"
R2. Message with messageSort=asynchCall from E7 to E15 "send({object:"startGame"})"
R3. Message with messageSort=asynchCall from E15 to E15 "adminSendParam()"
R4. Message with messageSort=synchCall from E15 to E13 "getParam()"
R5. Message with messageSort=reply from E13 to E15 "dico des params"
R6. Message with messageSort=asynchCall from E15 to E11 "send2All(x)"
R7. Message with messageSort=asynchCall from E11 to E18 "send(x)"
R8. Message with messageSort=asynchCall from E18 to E9 "send(x)"
R9. Message with messageSort=asynchCall from E9 to E2 "startGame(x)"
R10. Message with messageSort=asynchCall from E2 to E21 "switchScreen(sreenWait)"
R11. Message with messageSort=synchCall from E21 to E5 "close"
R12. Message with messageSort=synchCall from E21 to E2 "open"
R13. Message with messageSort=createMessage from E2 to E23
