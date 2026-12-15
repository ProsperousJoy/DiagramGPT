Draw the following UML diagram in UML XMI. It has 23 elements and 23 relationships.
Title: Connection - Nominal

Elements:
E1. Interaction "résurection - nominal"
E2. Lifeline "SwitchScreen" (inside E1)
E3. ActionExecutionSpecification "ActionExecSpec16" (inside E1)
E4. Lifeline (no label) (inside E1)
E5. Lifeline "ScreenWait" (inside E1)
E6. ActionExecutionSpecification "ActionExecSpec18" (inside E1)
E7. ActionExecutionSpecification "ActionExecSpec19" (inside E1)
E8. Lifeline "ScreenCo" (inside E1)
E9. ActionExecutionSpecification "ActionExecSpec6" (inside E1)
E10. ActionExecutionSpecification "ActionExecSpec17" (inside E1)
E11. ActionExecutionSpecification "ActionExecSpec8" (inside E1)
E12. Lifeline "Client" (inside E1)
E13. ActionExecutionSpecification "ActionExecSpec7" (inside E1)
E14. ActionExecutionSpecification "ActionExecSpec9" (inside E1)
E15. ActionExecutionSpecification "ActionExecSpec10" (inside E1)
E16. Lifeline "Server" (inside E1)
E17. ActionExecutionSpecification "ActionExecSpec12" (inside E1)
E18. ActionExecutionSpecification "ActionExecSpec13" (inside E1)
E19. Lifeline "Player" (inside E1)
E20. ActionExecutionSpecification "ActionExecSpec15" (inside E1)
E21. ActionExecutionSpecification "ActionExecSpec14" (inside E1)
E22. Lifeline "ClientJoueur" (inside E1)
E23. ActionExecutionSpecification "ActionExecSpec20" (inside E1)

Relationships:
R1. Message with messageSort=asynchCall from E4 to E8 "StartCo()"
R2. Message with messageSort=asynchCall from E8 to E12 "Connect2Serv(ip)"
R3. Message with messageSort=asynchCall from E12 to E8 "ConnectSuccess()"
R4. Message with messageSort=asynchCall from E8 to E12 "send(x)"
R5. Message with messageSort=asynchCall from E12 to E16 "init du canal ws (handShake)"
R6. Message with messageSort=createMessage from E16 to E19 "NewPlayer"
R7. Message with messageSort=asynchCall from E12 to E19 ""{x}""
R8. Message with messageSort=asynchCall from E19 to E19 "SetProfile"
R9. Message with messageSort=asynchCall from E19 to E16 "Send2All(msg)"
R10. Message with messageSort=asynchCall from E16 to E19 "Send"
R11. Message with messageSort=synchCall from E8 to E2 "SwitchScreen(ScreenWait)"
R12. Message with messageSort=synchCall from E2 to E8 "close()"
R13. Message with messageSort=asynchCall from E19 to E12 ""x""
R14. Message with messageSort=synchCall from E12 to E5 "nouvelUtilisateur(obj)"
R15. Message with messageSort=asynchSignal from E5 to ? ""affiche le nouvel utilisateur dans les logs""
R16. Message with messageSort=createMessage from E8 to E22 "new ClientJoueur"
R17. Message with messageSort=asynchCall from E8 to E22 "name=Username"
R18. Message with messageSort=asynchCall from E8 to E22 "team=Team"
R19. Message with messageSort=reply from E5 to E12 "_"
R20. Message with messageSort=reply from E2 to E8 "_"
R21. Message with messageSort=reply from E8 to E2 "_"
R22. Message with messageSort=synchCall from E2 to E5 "close()"
R23. Message with messageSort=reply from E5 to E2 "_"
