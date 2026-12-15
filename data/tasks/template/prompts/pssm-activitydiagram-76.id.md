Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 10 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Deferred007_Tester$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. AcceptEventAction "accept(Start)" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin "this" (di dalam E4)
E6. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E7. OutputPin "target" (di dalam E6)
E8. InputPin "tester" (di dalam E6)
E9. ForkNode "ForkNode1" (di dalam E1)
E10. CallOperationAction "call(op)" (di dalam E1)
E11. InputPin "p1" (di dalam E10)
E12. InputPin "target" (di dalam E10)
E13. ValueSpecificationAction "true" (di dalam E1)
E14. OutputPin "value" (di dalam E13)
E15. SendSignalAction "Send(Continue)" (di dalam E1)
E16. InputPin "target" (di dalam E15)
E17. SendSignalAction "Send(Continue)" (di dalam E1)
E18. InputPin "target" (di dalam E17)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E4
R3. ObjectFlow dari E5 ke E8
R4. ObjectFlow dari E7 ke E9
R5. ObjectFlow dari E9 ke E12
R6. ObjectFlow dari E14 ke E11
R7. ObjectFlow dari E9 ke E16
R8. ControlFlow dari E10 ke E15
R9. ControlFlow dari E15 ke E17
R10. ObjectFlow dari E9 ke E18
