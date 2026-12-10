Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 23 elemen dan 23 hubungan.
Judul: Connection - Nominal

Elemen:
E1. Interaction "résurection - nominal"
E2. Lifeline "SwitchScreen" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec16" (di dalam E1)
E4. Lifeline (tanpa label) (di dalam E1)
E5. Lifeline "ScreenWait" (di dalam E1)
E6. ActionExecutionSpecification "ActionExecSpec18" (di dalam E1)
E7. ActionExecutionSpecification "ActionExecSpec19" (di dalam E1)
E8. Lifeline "ScreenCo" (di dalam E1)
E9. ActionExecutionSpecification "ActionExecSpec6" (di dalam E1)
E10. ActionExecutionSpecification "ActionExecSpec17" (di dalam E1)
E11. ActionExecutionSpecification "ActionExecSpec8" (di dalam E1)
E12. Lifeline "Client" (di dalam E1)
E13. ActionExecutionSpecification "ActionExecSpec7" (di dalam E1)
E14. ActionExecutionSpecification "ActionExecSpec9" (di dalam E1)
E15. ActionExecutionSpecification "ActionExecSpec10" (di dalam E1)
E16. Lifeline "Server" (di dalam E1)
E17. ActionExecutionSpecification "ActionExecSpec12" (di dalam E1)
E18. ActionExecutionSpecification "ActionExecSpec13" (di dalam E1)
E19. Lifeline "Player" (di dalam E1)
E20. ActionExecutionSpecification "ActionExecSpec15" (di dalam E1)
E21. ActionExecutionSpecification "ActionExecSpec14" (di dalam E1)
E22. Lifeline "ClientJoueur" (di dalam E1)
E23. ActionExecutionSpecification "ActionExecSpec20" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E4 ke E8 "StartCo()"
R2. Message dengan messageSort=asynchCall dari E8 ke E12 "Connect2Serv(ip)"
R3. Message dengan messageSort=asynchCall dari E12 ke E8 "ConnectSuccess()"
R4. Message dengan messageSort=asynchCall dari E8 ke E12 "send(x)"
R5. Message dengan messageSort=asynchCall dari E12 ke E16 "init du canal ws (handShake)"
R6. Message dengan messageSort=createMessage dari E16 ke E19 "NewPlayer"
R7. Message dengan messageSort=asynchCall dari E12 ke E19 ""{x}""
R8. Message dengan messageSort=asynchCall dari E19 ke E19 "SetProfile"
R9. Message dengan messageSort=asynchCall dari E19 ke E16 "Send2All(msg)"
R10. Message dengan messageSort=asynchCall dari E16 ke E19 "Send"
R11. Message dengan messageSort=synchCall dari E8 ke E2 "SwitchScreen(ScreenWait)"
R12. Message dengan messageSort=synchCall dari E2 ke E8 "close()"
R13. Message dengan messageSort=asynchCall dari E19 ke E12 ""x""
R14. Message dengan messageSort=synchCall dari E12 ke E5 "nouvelUtilisateur(obj)"
R15. Message dengan messageSort=asynchSignal dari E5 ke ? ""affiche le nouvel utilisateur dans les logs""
R16. Message dengan messageSort=createMessage dari E8 ke E22 "new ClientJoueur"
R17. Message dengan messageSort=asynchCall dari E8 ke E22 "name=Username"
R18. Message dengan messageSort=asynchCall dari E8 ke E22 "team=Team"
R19. Message dengan messageSort=reply dari E5 ke E12 "_"
R20. Message dengan messageSort=reply dari E2 ke E8 "_"
R21. Message dengan messageSort=reply dari E8 ke E2 "_"
R22. Message dengan messageSort=synchCall dari E2 ke E5 "close()"
R23. Message dengan messageSort=reply dari E5 ke E2 "_"
