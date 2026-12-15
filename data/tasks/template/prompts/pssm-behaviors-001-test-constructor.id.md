Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 7 elemen dan 3 hubungan.
Judul: Behaviors_001_Test - constructor

Elemen:
E1. Activity "Behavior001_Test$method$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. CallBehaviorAction "Call(Target constructor)" (di dalam E1)
E4. OutputPin "return" (di dalam E3)
E5. ReadSelfAction "this" (di dalam E1)
E6. OutputPin "this" (di dalam E5)
E7. ActivityParameterNode "return" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E5
R3. ObjectFlow dari E6 ke E7
