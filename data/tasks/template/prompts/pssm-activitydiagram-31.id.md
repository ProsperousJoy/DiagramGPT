Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 9 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Transition010_Tester$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "this" (di dalam E3)
E5. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E6. InputPin "this" (di dalam E5)
E7. OutputPin "target" (di dalam E5)
E8. ForkNode "ForkNode1" (di dalam E1)
E9. SendSignalAction "Send(AnotherSignal)" (di dalam E1)
E10. InputPin "target" (di dalam E9)
E11. SendSignalAction "Send(AnotherSignal)" (di dalam E1)
E12. InputPin "target" (di dalam E11)
E13. SendSignalAction "Send(Continue)" (di dalam E1)
E14. InputPin "target" (di dalam E13)
E15. AcceptEventAction "Wai(Start)" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E15
R2. ObjectFlow dari E4 ke E6
R3. ObjectFlow dari E7 ke E8
R4. ObjectFlow dari E8 ke E10
R5. ObjectFlow dari E8 ke E12
R6. ObjectFlow dari E8 ke E14
R7. ControlFlow dari E9 ke E11
R8. ControlFlow dari E11 ke E13
R9. ControlFlow dari E15 ke E3
