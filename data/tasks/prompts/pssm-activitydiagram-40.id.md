Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 10 elemen dan 4 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Exiting005_Tester$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. AcceptEventAction "wait(Start)" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin "tester" (di dalam E4)
E6. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E7. InputPin "tester" (di dalam E6)
E8. OutputPin "target" (di dalam E6)
E9. SendSignalAction "Send(Continue)" (di dalam E1)
E10. InputPin "target" (di dalam E9)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E4
R3. ObjectFlow dari E5 ke E7
R4. ObjectFlow dari E8 ke E10
