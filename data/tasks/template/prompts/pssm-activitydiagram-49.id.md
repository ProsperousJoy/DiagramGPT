Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 6 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "entry"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "this" (di dalam E3)
E5. ForkNode "ForkNode1" (di dalam E1)
E6. CallOperationAction "Call(updateBalance)" (di dalam E1)
E7. InputPin "value" (di dalam E6)
E8. InputPin "target" (di dalam E6)
E9. CallOperationAction "Call(trace)" (di dalam E1)
E10. InputPin "segment" (di dalam E9)
E11. InputPin "target" (di dalam E9)
E12. ValueSpecificationAction "100" (di dalam E1)
E13. OutputPin "value" (di dalam E12)
E14. ValueSpecificationAction "S1.2(entry)" (di dalam E1)
E15. OutputPin "value" (di dalam E14)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E5
R3. ObjectFlow dari E5 ke E8
R4. ObjectFlow dari E5 ke E11
R5. ObjectFlow dari E15 ke E10
R6. ObjectFlow dari E13 ke E7
