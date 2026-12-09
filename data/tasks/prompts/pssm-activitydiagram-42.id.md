Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 6 elemen dan 2 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "increment"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. CallOperationAction "increment" (di dalam E1)
E4. InputPin "target" (di dalam E3)
E5. ReadSelfAction "this" (di dalam E1)
E6. OutputPin "target" (di dalam E5)

Hubungan:
R1. ObjectFlow dari E6 ke E4
R2. ControlFlow dari E2 ke E5
