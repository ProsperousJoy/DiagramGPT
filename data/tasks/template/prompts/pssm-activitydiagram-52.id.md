Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 9 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Deferred001_Tester$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ForkNode "ForkNode1" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin "this" (di dalam E4)
E6. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E7. InputPin "tester" (di dalam E6)
E8. OutputPin "target" (di dalam E6)
E9. SendSignalAction "Send(Continue)" (di dalam E1)
E10. InputPin "target" (di dalam E9)
E11. SendSignalAction "Send(AnotherSignal)" (di dalam E1)
E12. InputPin "target" (di dalam E11)
E13. AcceptEventAction "Accept(Start)" (di dalam E1)
E14. SendSignalAction "Send(Pending)" (di dalam E1)
E15. InputPin "target" (di dalam E14)

Hubungan:
R1. ControlFlow dari E2 ke E13
R2. ObjectFlow dari E5 ke E7
R3. ObjectFlow dari E8 ke E3
R4. ObjectFlow dari E3 ke E10
R5. ObjectFlow dari E3 ke E12
R6. ControlFlow dari E9 ke E11
R7. ControlFlow dari E13 ke E4
R8. ControlFlow dari E11 ke E14
R9. ObjectFlow dari E3 ke E15
