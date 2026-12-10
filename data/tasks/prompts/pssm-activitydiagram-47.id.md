Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 6 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Standalone001_Test$factory"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. CreateObjectAction "create(Standalone001_Test)" (di dalam E1)
E4. OutputPin "instance" (di dalam E3)
E5. ForkNode "ForkNode1" (di dalam E1)
E6. InputPin "target" (di dalam E1)
E7. InputPin "target" (di dalam E1)
E8. CallOperationAction "Call("Standalone001_Test")" (di dalam E1)
E9. OutputPin "result" (di dalam E8)
E10. InputPin "target" (di dalam E8)
E11. ActivityParameterNode "Return" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E5
R3. ObjectFlow dari E5 ke E6
R4. ObjectFlow dari E5 ke E7
R5. ObjectFlow dari E5 ke E10
R6. ObjectFlow dari E9 ke E11
