Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 8 elemen dan 6 hubungan.
Judul: 1. New Release History 

Elemen:
E1. Interaction "2.2.1 New Release History"
E2. Lifeline "Lifeline" (di dalam E1)
E3. ActionExecutionSpecification "ActionExecSpec" (di dalam E1)
E4. Lifeline "Lifeline0" (di dalam E1)
E5. ActionExecutionSpecification "ActionExecSpec0" (di dalam E1)
E6. Lifeline (tanpa label) (di dalam E1)
E7. ActionExecutionSpecification "ActionExecSpec3" (di dalam E1)
E8. DestructionOccurrenceSpecification "DestructionOccurrenceSpecification0" (di dalam E1)

Hubungan:
R1. Message dengan messageSort=synchCall dari E2 ke E4 "createNewHistory_Message"
R2. Message dengan messageSort=synchCall dari E4 ke E6 "getReleaseHistory_Message"
R3. Message dengan messageSort=reply dari E6 ke E4 "ReleaseHistory"
R4. Message dengan messageSort=asynchCall dari E4 ke E2 "setRHList_Message"
R5. Message dengan messageSort=asynchCall dari E4 ke E2 "setLawsValidity_Message"
R6. Message dengan messageSort=asynchCall dari E4 ke E2 "redraw_Message"
