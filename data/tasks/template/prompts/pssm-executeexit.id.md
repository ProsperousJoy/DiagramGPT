Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: executeExit

Elemen:
E1. Activity "exit"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "this" (di dalam E3)
E5. ValueSpecificationAction "S1(exit)" (di dalam E1)
E6. OutputPin "value" (di dalam E5)
E7. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E8. CallOperationAction "Call(trace)" (di dalam E1)
E9. InputPin "segment" (di dalam E8)
E10. InputPin "target" (di dalam E8)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E6 ke E9
R3. ObjectFlow dari E4 ke E10
R4. ControlFlow dari E8 ke E7
