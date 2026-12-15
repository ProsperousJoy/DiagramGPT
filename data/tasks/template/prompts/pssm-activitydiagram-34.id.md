Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 14 elemen dan 8 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Event016_Tester_A$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E4. InputPin "target" (di dalam E3)
E5. OutputPin "testable" (di dalam E3)
E6. AcceptEventAction "wait(start)" (di dalam E1)
E7. ReadSelfAction "this" (di dalam E1)
E8. OutputPin "this" (di dalam E7)
E9. ForkNode "ForkNode1" (di dalam E1)
E10. SendSignalAction "Send(Continue)" (di dalam E1)
E11. InputPin "target" (di dalam E10)
E12. SendSignalAction "Send(Continue)" (di dalam E1)
E13. InputPin "target" (di dalam E12)
E14. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E6
R2. ControlFlow dari E6 ke E7
R3. ObjectFlow dari E8 ke E4
R4. ObjectFlow dari E5 ke E9
R5. ObjectFlow dari E9 ke E11
R6. ObjectFlow dari E9 ke E13
R7. ControlFlow dari E10 ke E12
R8. ControlFlow dari E12 ke E14
