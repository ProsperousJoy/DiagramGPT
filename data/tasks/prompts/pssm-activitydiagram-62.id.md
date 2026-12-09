Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 16 elemen dan 6 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Event019_Tester_B$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. AcceptEventAction "accept(Start)" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin "this" (di dalam E4)
E6. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E7. InputPin "tester" (di dalam E6)
E8. OutputPin "target" (di dalam E6)
E9. CallOperationAction "call(op)" (di dalam E1)
E10. InputPin "p1" (di dalam E9)
E11. InputPin "p2" (di dalam E9)
E12. InputPin "target" (di dalam E9)
E13. ValueSpecificationAction "input" (di dalam E1)
E14. OutputPin "value" (di dalam E13)
E15. ValueSpecificationAction "42" (di dalam E1)
E16. OutputPin "value" (di dalam E15)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E4
R3. ObjectFlow dari E5 ke E7
R4. ObjectFlow dari E8 ke E12
R5. ObjectFlow dari E16 ke E10
R6. ObjectFlow dari E14 ke E11
