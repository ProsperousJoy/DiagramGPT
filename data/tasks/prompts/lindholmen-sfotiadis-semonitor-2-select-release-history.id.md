Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 5 elemen dan 3 hubungan.
Judul: 2. Select Release History

Elemen:
E1. Interaction "2.2.2 Select Release History"
E2. Lifeline "Lifeline" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)
E4. Lifeline "Lifeline0" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "selectRH_Message"
R2. Message dengan messageSort=asynchCall dari E4 ke E2 "setLawsValidity_Message"
R3. Message dengan messageSort=asynchCall dari E4 ke E2 "redraw_Message"
