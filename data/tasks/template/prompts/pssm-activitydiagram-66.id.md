Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 23 elemen dan 12 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Event019_Tester_D$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. AcceptEventAction "accept(Start)" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin "this" (di dalam E4)
E6. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E7. InputPin "tester" (di dalam E6)
E8. OutputPin "target" (di dalam E6)
E9. ForkNode "ForkNode1" (di dalam E1)
E10. CallOperationAction "call(trace)" (di dalam E1)
E11. InputPin "segment" (di dalam E10)
E12. InputPin "target" (di dalam E10)
E13. CallOperationAction "call(op)" (di dalam E1)
E14. InputPin "target" (di dalam E13)
E15. OutputPin "output" (di dalam E13)
E16. SendSignalAction "Send(Continue)" (di dalam E1)
E17. InputPin "target" (di dalam E16)
E18. CallBehaviorAction "format" (di dalam E1)
E19. InputPin "input" (di dalam E18)
E20. InputPin "value" (di dalam E18)
E21. OutputPin (tanpa label) (di dalam E18)
E22. ValueSpecificationAction "false" (di dalam E1)
E23. OutputPin "value" (di dalam E22)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E4
R3. ObjectFlow dari E5 ke E7
R4. ObjectFlow dari E8 ke E9
R5. ObjectFlow dari E9 ke E12
R6. ObjectFlow dari E9 ke E14
R7. ObjectFlow dari E15 ke E20
R8. ControlFlow dari E13 ke E16
R9. ObjectFlow dari E9 ke E17
R10. ControlFlow dari E10 ke E16
R11. ObjectFlow dari E23 ke E19
R12. ObjectFlow dari E21 ke E11
