Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: doTraversal

Elemen:
E1. Activity "doTraversal"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "this" (di dalam E3)
E5. CallOperationAction "Call(trace)" (di dalam E1)
E6. InputPin "segment" (di dalam E5)
E7. InputPin "target" (di dalam E5)
E8. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E9. ValueSpecificationAction "T1(effect)" (di dalam E1)
E10. OutputPin "value" (di dalam E9)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E7
R3. ControlFlow dari E5 ke E8
R4. ObjectFlow dari E10 ke E6
