Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 6 elemen dan 2 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "effect"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "target" (di dalam E3)
E5. CallOperationAction "call(init)" (di dalam E1)
E6. InputPin "target" (di dalam E5)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E6
