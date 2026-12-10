Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 6 hubungan.
Judul: Capture - Nominal

Elemen:
E1. Interaction "Capture - Nominal"
E2. Lifeline (tanpa label) (di dalam E1)
E3. Lifeline "Zone" (di dalam E1)
E4. Lifeline "ScreenMap" (di dalam E1)
E5. Lifeline "Client" (di dalam E1)
E6. Lifeline "Server" (di dalam E1)
E7. ActionExecutionSpecification "ActionExecSpec23" (di dalam E1)
E8. Lifeline "Player" (di dalam E1)
E9. ActionExecutionSpecification "ActionExecSpec22" (di dalam E1)
E10. Lifeline "Zone3" (di dalam E1)
E11. ActionExecutionSpecification "ActionExecSpec24" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=asynchCall dari E2 ke E5 "updatePos()"
R2. Message dengan messageSort=asynchCall dari E5 ke E8 "envoie du JSON de la position"
R3. Message dengan messageSort=synchCall dari E8 ke E6 "getZones()"
R4. Message dengan messageSort=reply dari E6 ke E8 "zones"
R5. Message dengan messageSort=synchCall dari E8 ke E10 "getID()"
R6. Message dengan messageSort=reply dari E10 ke E8 "3"
