Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 7 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Behavior004_Tester$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "this" (di dalam E3)
E5. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E6. InputPin "tester" (di dalam E5)
E7. OutputPin "target" (di dalam E5)
E8. SendSignalAction "Send(AnotherSignal)" (di dalam E1)
E9. InputPin "target" (di dalam E8)
E10. AcceptEventAction "accept(Start)" (di dalam E1)
E11. ForkNode "ForkNode1" (di dalam E1)
E12. SendSignalAction "Send(Continue)" (di dalam E1)
E13. InputPin "target" (di dalam E12)

Hubungan:
R1. ControlFlow dari E2 ke E10
R2. ObjectFlow dari E4 ke E6
R3. ObjectFlow dari E7 ke E11
R4. ControlFlow dari E10 ke E3
R5. ObjectFlow dari E11 ke E9
R6. ObjectFlow dari E11 ke E13
R7. ControlFlow dari E8 ke E12
