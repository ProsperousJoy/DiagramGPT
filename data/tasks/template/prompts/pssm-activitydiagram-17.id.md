Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 5 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Transition022_Test$method$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. CallBehaviorAction "Call(Target constructor)" (di dalam E1)
E4. OutputPin "return" (di dalam E3)
E5. ReadSelfAction "this" (di dalam E1)
E6. OutputPin "this" (di dalam E5)
E7. AddStructuralFeatureValueAction "write(count)" (di dalam E1)
E8. InputPin "target" (di dalam E7)
E9. InputPin "value" (di dalam E7)
E10. OutputPin "target" (di dalam E7)
E11. ValueSpecificationAction "0" (di dalam E1)
E12. OutputPin "value" (di dalam E11)
E13. ActivityParameterNode "this" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E6 ke E8
R3. ControlFlow dari E3 ke E5
R4. ObjectFlow dari E10 ke E13
R5. ObjectFlow dari E12 ke E9
