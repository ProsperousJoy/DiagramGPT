Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 12 elemen dan 6 hubungan.
Judul: Target constructor

Elemen:
E1. Activity "Target$method$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. CreateObjectAction "Create(TraceBuilder)" (di dalam E1)
E4. OutputPin "builder" (di dalam E3)
E5. ForkNode "ForkNode1" (di dalam E1)
E6. ReadSelfAction "this" (di dalam E1)
E7. OutputPin "this" (di dalam E6)
E8. AddStructuralFeatureValueAction "write(traceBuilder)" (di dalam E1)
E9. InputPin "this" (di dalam E8)
E10. InputPin "value" (di dalam E8)
E11. OutputPin "target" (di dalam E8)
E12. ActivityParameterNode "this" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E5
R2. ControlFlow dari E5 ke E3
R3. ControlFlow dari E5 ke E6
R4. ObjectFlow dari E7 ke E9
R5. ObjectFlow dari E4 ke E10
R6. ObjectFlow dari E11 ke E12
