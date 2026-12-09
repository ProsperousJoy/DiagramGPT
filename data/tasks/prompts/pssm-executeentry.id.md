Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: executeEntry

Elemen:
E1. Activity "entry"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "this" (di dalam E3)
E5. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E6. CallOperationAction "trace" (di dalam E1)
E7. InputPin "segment" (di dalam E6)
E8. InputPin "target" (di dalam E6)
E9. ValueSpecificationAction "S1(entry)" (di dalam E1)
E10. OutputPin "value" (di dalam E9)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E8
R3. ControlFlow dari E6 ke E5
R4. ObjectFlow dari E10 ke E7
