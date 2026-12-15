Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 22 elemen dan 10 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Event019_Tester_C$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. AcceptEventAction "accept(Start)" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin "this" (di dalam E4)
E6. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E7. InputPin "tester" (di dalam E6)
E8. OutputPin "target" (di dalam E6)
E9. CallOperationAction "call(op1)" (di dalam E1)
E10. InputPin "p1" (di dalam E9)
E11. InputPin "p2" (di dalam E9)
E12. InputPin "target" (di dalam E9)
E13. ValueSpecificationAction "input" (di dalam E1)
E14. OutputPin "value" (di dalam E13)
E15. ValueSpecificationAction "42" (di dalam E1)
E16. OutputPin "value" (di dalam E15)
E17. ForkNode "ForkNode1" (di dalam E1)
E18. CallOperationAction "Call(op2)" (di dalam E1)
E19. InputPin "p1" (di dalam E18)
E20. InputPin "target" (di dalam E18)
E21. ValueSpecificationAction "true" (di dalam E1)
E22. OutputPin "value" (di dalam E21)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E4
R3. ObjectFlow dari E5 ke E7
R4. ObjectFlow dari E8 ke E17
R5. ObjectFlow dari E16 ke E10
R6. ObjectFlow dari E14 ke E11
R7. ObjectFlow dari E17 ke E12
R8. ObjectFlow dari E17 ke E20
R9. ObjectFlow dari E22 ke E19
R10. ControlFlow dari E9 ke E18
