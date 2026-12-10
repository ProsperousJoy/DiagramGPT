Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 7 elemen dan 3 hubungan.
Judul: 3. Return to Main View

Elemen:
E1. Interaction "2.2.3 Returnt to Main View"
E2. Lifeline "Lifeline" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)
E4. Lifeline "Lifeline0" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E6. Lifeline "Lifeline1" (di dalam E1)
E7. ActionExecutionSpecification "ActionExecSpec1" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "showMainView_Message"
R2. Message dengan messageSort=asynchCall dari E4 ke E2 "hide_Message"
R3. Message dengan messageSort=synchCall dari E4 ke E6 "show_Message"
