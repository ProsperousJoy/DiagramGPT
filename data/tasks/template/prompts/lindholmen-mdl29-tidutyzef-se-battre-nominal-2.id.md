Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 8 hubungan.
Judul: Se Battre - Nominal

Elemen:
E1. Interaction "résurection - nominal"
E2. Lifeline (tanpa label) (di dalam E1)
E3. Lifeline "JS.client" (di dalam E1)
E4. ActionExecutionSpecification "MAJ_pos_GPS(client)" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec1" (di dalam E1)
E6. ActionExecutionSpecification "ActionExecSpec3" (di dalam E1)
E7. Lifeline "Serveur" (di dalam E1)
E8. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)
E9. Lifeline "clientCo" (di dalam E1)
E10. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E11. ActionExecutionSpecification "ActionExecSpec2" (di dalam E1)
E12. Lifeline "Battle" (di dalam E1)
E13. ActionExecutionSpecification "Constructeur" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E3 "updatePos( position )"
R2. Message dengan messageSort=asynchCall dari E3 ke E7 "{ object: "updates", pos: [0, 0] }"
R3. Message dengan messageSort=asynchCall dari E9 ke E3 "{ object: "startBattle", against: "j2" }"
R4. Message dengan messageSort=createMessage dari E7 ke E12 "new Battle"
R5. Message dengan messageSort=synchCall dari E7 ke E12 "new Battle(self, client2)"
R6. Message dengan messageSort=synchCall dari E12 ke E9 "setStatus( "Battle" )"
R7. Message dengan messageSort=synchCall dari E12 ke E9 "send( { object: "startBattle", against: "j2" } )"
R8. Message dengan messageSort=asynchCall dari E2 ke E3 ""ciseau""
