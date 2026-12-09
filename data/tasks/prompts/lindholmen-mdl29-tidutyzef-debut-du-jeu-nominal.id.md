Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 23 elemen dan 13 hubungan.
Judul: Debut du jeu - Nominal

Elemen:
E1. Interaction "résurection - nominal"
E2. Lifeline "ScreenMap" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec48" (di dalam E1)
E4. ActionExecutionSpecification "ActionExecSpec45" (di dalam E1)
E5. Lifeline "ScreenWait" (di dalam E1)
E6. ActionExecutionSpecification "ActionExecSpec47" (di dalam E1)
E7. Lifeline "ClientAdmin" (di dalam E1)
E8. ActionExecutionSpecification "ActionExecSpec38" (di dalam E1)
E9. Lifeline "Client J1" (di dalam E1)
E10. ActionExecutionSpecification "ActionExecSpec44" (di dalam E1)
E11. Lifeline "Server" (di dalam E1)
E12. ActionExecutionSpecification "ActionExecSpec42" (di dalam E1)
E13. Lifeline "Params" (di dalam E1)
E14. ActionExecutionSpecification "ActionExecSpec41" (di dalam E1)
E15. Lifeline "Player(Admin)" (di dalam E1)
E16. ActionExecutionSpecification "ActionExecSpec39" (di dalam E1)
E17. ActionExecutionSpecification "ActionExecSpec40" (di dalam E1)
E18. Lifeline "Player J1" (di dalam E1)
E19. ActionExecutionSpecification "ActionExecSpec43" (di dalam E1)
E20. Lifeline "Admin" (di dalam E1)
E21. Lifeline "switchScreen" (di dalam E1)
E22. ActionExecutionSpecification "ActionExecSpec46" (di dalam E1)
E23. Lifeline "zone" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E20 ke E7 "send({Object:"startGame"})"
R2. Message dengan messageSort=asynchCall dari E7 ke E15 "send({object:"startGame"})"
R3. Message dengan messageSort=asynchCall dari E15 ke E15 "adminSendParam()"
R4. Message dengan messageSort=synchCall dari E15 ke E13 "getParam()"
R5. Message dengan messageSort=reply dari E13 ke E15 "dico des params"
R6. Message dengan messageSort=asynchCall dari E15 ke E11 "send2All(x)"
R7. Message dengan messageSort=asynchCall dari E11 ke E18 "send(x)"
R8. Message dengan messageSort=asynchCall dari E18 ke E9 "send(x)"
R9. Message dengan messageSort=asynchCall dari E9 ke E2 "startGame(x)"
R10. Message dengan messageSort=asynchCall dari E2 ke E21 "switchScreen(sreenWait)"
R11. Message dengan messageSort=synchCall dari E21 ke E5 "close"
R12. Message dengan messageSort=synchCall dari E21 ke E2 "open"
R13. Message dengan messageSort=createMessage dari E2 ke E23
