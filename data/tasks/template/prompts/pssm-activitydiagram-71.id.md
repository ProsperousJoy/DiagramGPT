Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "doActivity"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. AcceptEventAction "accept(Continue)" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin (tanpa label) (di dalam E4)
E6. CallOperationAction "call('trace')" (di dalam E1)
E7. InputPin "segment" (di dalam E6)
E8. InputPin "target" (di dalam E6)
E9. ValueSpecificationAction "S1.1(doActivity)" (di dalam E1)
E10. OutputPin (tanpa label) (di dalam E9)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E4
R3. ObjectFlow dari E5 ke E8
R4. ObjectFlow dari E10 ke E7
