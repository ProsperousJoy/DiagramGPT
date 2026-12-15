Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 10 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Event019_Tester_A$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. AcceptEventAction "wait(Start)" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin "tester" (di dalam E4)
E6. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E7. InputPin "o" (di dalam E6)
E8. OutputPin "target" (di dalam E6)
E9. CallOperationAction "call(op)" (di dalam E1)
E10. InputPin "target" (di dalam E9)
E11. ForkNode "ForkNode1" (di dalam E1)
E12. CallOperationAction "call('trace')" (di dalam E1)
E13. InputPin "segment" (di dalam E12)
E14. InputPin "target" (di dalam E12)
E15. ValueSpecificationAction "End" (di dalam E1)
E16. OutputPin (tanpa label) (di dalam E15)
E17. SendSignalAction "send(Continue)" (di dalam E1)
E18. InputPin "target" (di dalam E17)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E4
R3. ObjectFlow dari E5 ke E7
R4. ObjectFlow dari E8 ke E11
R5. ObjectFlow dari E11 ke E10
R6. ObjectFlow dari E11 ke E14
R7. ControlFlow dari E9 ke E12
R8. ObjectFlow dari E16 ke E13
R9. ControlFlow dari E12 ke E17
R10. ObjectFlow dari E11 ke E18
