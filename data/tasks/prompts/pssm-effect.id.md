Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: effect

Elemen:
E1. Activity "effect"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. CallBehaviorAction "call('p$method$1')" (di dalam E1)
E4. ValueSpecificationAction ""Call('op')"" (di dalam E1)
E5. OutputPin "value" (di dalam E4)
E6. ReadSelfAction "this" (di dalam E1)
E7. OutputPin "this" (di dalam E6)
E8. CallOperationAction "call(trace)" (di dalam E1)
E9. InputPin "segment" (di dalam E8)
E10. InputPin "target" (di dalam E8)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E6
R3. ObjectFlow dari E5 ke E9
R4. ObjectFlow dari E7 ke E10
