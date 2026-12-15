Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 24 elemen dan 18 hubungan.
Judul: Capture - Nominal

Elemen:
E1. Interaction "résurection - nominal"
E2. Lifeline (tanpa label) (di dalam E1)
E3. Lifeline "Zone" (di dalam E1)
E4. ActionExecutionSpecification "ActionExecSpec34" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec37" (di dalam E1)
E6. Lifeline "ScreenMap" (di dalam E1)
E7. ActionExecutionSpecification "ActionExecSpec32" (di dalam E1)
E8. ActionExecutionSpecification "ActionExecSpec33" (di dalam E1)
E9. ActionExecutionSpecification "ActionExecSpec36" (di dalam E1)
E10. Lifeline "Client" (di dalam E1)
E11. ActionExecutionSpecification "ActionExecSpec31" (di dalam E1)
E12. ActionExecutionSpecification "ActionExecSpec35" (di dalam E1)
E13. Lifeline "Server" (di dalam E1)
E14. ActionExecutionSpecification "ActionExecSpec23" (di dalam E1)
E15. ActionExecutionSpecification "ActionExecSpec25" (di dalam E1)
E16. ActionExecutionSpecification "ActionExecSpec28" (di dalam E1)
E17. Lifeline "Player" (di dalam E1)
E18. ActionExecutionSpecification "ActionExecSpec26" (di dalam E1)
E19. ActionExecutionSpecification "ActionExecSpec22" (di dalam E1)
E20. ActionExecutionSpecification "ActionExecSpec30" (di dalam E1)
E21. Lifeline "Zone3" (di dalam E1)
E22. ActionExecutionSpecification "ActionExecSpec24" (di dalam E1)
E23. ActionExecutionSpecification "ActionExecSpec27" (di dalam E1)
E24. ActionExecutionSpecification "ActionExecSpec29" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E10 "updatePos()"
R2. Message dengan messageSort=asynchCall dari E10 ke E17 "envoie du JSON de la position"
R3. Message dengan messageSort=synchCall dari E17 ke E13 "getZones()"
R4. Message dengan messageSort=reply dari E13 ke E17 "zones"
R5. Message dengan messageSort=synchCall dari E17 ke E21 "getID()"
R6. Message dengan messageSort=reply dari E21 ke E17 "3"
R7. Message dengan messageSort=asynchCall dari E17 ke E13 "send2all"
R8. Message dengan messageSort=asynchCall dari E13 ke E17 "Send(y)"
R9. Message dengan messageSort=asynchCall dari E17 ke E21 "AddEnnemy2Radius(self)"
R10. Message dengan messageSort=asynchCall dari E21 ke E13 "Send2All()"
R11. Message dengan messageSort=asynchCall dari E13 ke E17 "send(z)"
R12. Message dengan messageSort=asynchCall dari E17 ke E10 "send(y)"
R13. Message dengan messageSort=asynchCall dari E10 ke E6 "debutCaptureZone()"
R14. Message dengan messageSort=reply dari E6 ke E6 ""Notif""
R15. Message dengan messageSort=asynchCall dari E6 ke E3 "clignotant()"
R16. Message dengan messageSort=asynchCall dari E17 ke E10 "send(z)"
R17. Message dengan messageSort=asynchCall dari E10 ke E6 "finCaptureZone()"
R18. Message dengan messageSort=asynchCall dari E6 ke E3 "Zone.setTeam()"
