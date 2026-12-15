Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 12 elemen dan 5 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "effect"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. CallOperationAction "Call(initializeBalance)" (di dalam E1)
E4. InputPin "target" (di dalam E3)
E5. ReadSelfAction "this" (di dalam E1)
E6. OutputPin "this" (di dalam E5)
E7. ForkNode "ForkNode1" (di dalam E1)
E8. CallOperationAction "Call(trace)" (di dalam E1)
E9. InputPin "segment" (di dalam E8)
E10. InputPin "target" (di dalam E8)
E11. ValueSpecificationAction "T2(effect)" (di dalam E1)
E12. OutputPin "value" (di dalam E11)

Hubungan:
R1. ControlFlow dari E2 ke E5
R2. ObjectFlow dari E6 ke E7
R3. ObjectFlow dari E7 ke E4
R4. ObjectFlow dari E7 ke E10
R5. ObjectFlow dari E12 ke E9
