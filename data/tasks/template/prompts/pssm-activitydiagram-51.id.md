Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 7 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "exit"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "this" (di dalam E3)
E5. CallOperationAction "Call(trace)" (di dalam E1)
E6. InputPin "segment" (di dalam E5)
E7. InputPin "target" (di dalam E5)
E8. ValueSpecificationAction "S1(exit)" (di dalam E1)
E9. OutputPin "value" (di dalam E8)
E10. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E11. ForkNode "ForkNode1" (di dalam E1)
E12. SendSignalAction "Send(AnotherSignal)" (di dalam E1)
E13. InputPin "target" (di dalam E12)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E11
R3. ObjectFlow dari E9 ke E6
R4. ObjectFlow dari E11 ke E7
R5. ControlFlow dari E5 ke E12
R6. ControlFlow dari E12 ke E10
R7. ObjectFlow dari E11 ke E13
