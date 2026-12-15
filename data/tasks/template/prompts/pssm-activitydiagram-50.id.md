Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 13 elemen dan 7 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Standalone001_Tester$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "tester" (di dalam E3)
E5. AcceptEventAction "wait(Start)" (di dalam E1)
E6. ReadStructuralFeatureAction "read(testabel)" (di dalam E1)
E7. InputPin "tester" (di dalam E6)
E8. OutputPin "target" (di dalam E6)
E9. ForkNode "ForkNode1" (di dalam E1)
E10. SendSignalAction "Send(Continue)" (di dalam E1)
E11. InputPin "test" (di dalam E10)
E12. SendSignalAction "Send(Continue)" (di dalam E1)
E13. InputPin "test" (di dalam E12)

Hubungan:
R1. ControlFlow dari E2 ke E5
R2. ControlFlow dari E5 ke E3
R3. ObjectFlow dari E4 ke E7
R4. ObjectFlow dari E8 ke E9
R5. ControlFlow dari E10 ke E12
R6. ObjectFlow dari E9 ke E11
R7. ObjectFlow dari E9 ke E13
