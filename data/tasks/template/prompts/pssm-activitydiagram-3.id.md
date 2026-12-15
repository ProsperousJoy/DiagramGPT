Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 4 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Behavior001_SemanticTest$method$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "this" (di dalam E3)
E5. AddStructuralFeatureValueAction "write(name)" (di dalam E1)
E6. InputPin "target" (di dalam E5)
E7. InputPin "value" (di dalam E5)
E8. OutputPin "result" (di dalam E5)
E9. ValueSpecificationAction "name" (di dalam E1)
E10. OutputPin "value" (di dalam E9)
E11. ActivityParameterNode "return" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E6
R3. ObjectFlow dari E8 ke E11
R4. ObjectFlow dari E10 ke E7
