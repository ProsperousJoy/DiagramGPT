Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 16 elemen dan 11 hubungan.
Judul: resurection - Nominal

Elemen:
E1. Interaction "résurection - nominal"
E2. Lifeline (tanpa label) (di dalam E1)
E3. Lifeline "ScreenMap" (di dalam E1)
E4. ActionExecutionSpecification "ActionExecSpec54" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec57" (di dalam E1)
E6. Lifeline "Client" (di dalam E1)
E7. ActionExecutionSpecification "ActionExecSpec49" (di dalam E1)
E8. ActionExecutionSpecification "ActionExecSpec53" (di dalam E1)
E9. ActionExecutionSpecification "ActionExecSpec56" (di dalam E1)
E10. Lifeline "Player" (di dalam E1)
E11. ActionExecutionSpecification "ActionExecSpec50" (di dalam E1)
E12. ActionExecutionSpecification "ActionExecSpec52" (di dalam E1)
E13. ActionExecutionSpecification "ActionExecSpec55" (di dalam E1)
E14. Lifeline "zone team" (di dalam E1)
E15. ActionExecutionSpecification "ActionExecSpec51" (di dalam E1)
E16. DurationConstraint "DurationConstraint" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E6 "updatePos()"
R2. Message dengan messageSort=asynchCall dari E6 ke E10 "send(x)"
R3. Message dengan messageSort=asynchCall dari E10 ke E14 "userAddToRadius"
R4. Message dengan messageSort=asynchCall dari E14 ke E10 "send(y)"
R5. Message dengan messageSort=asynchCall dari E10 ke E6 "send(y)"
R6. Message dengan messageSort=asynchCall dari E6 ke E3 "startRegen()"
R7. Message dengan messageSort=asynchCall dari E3 ke E2 ""Affichage compte à rebour""
R8. Message dengan messageSort=asynchCall dari E14 ke E10 "send(z)"
R9. Message dengan messageSort=asynchCall dari E10 ke E6 "send(z)"
R10. Message dengan messageSort=asynchCall dari E6 ke E3 "endRegen()"
R11. Message dengan messageSort=asynchCall dari E3 ke E2 ""You are alive""
