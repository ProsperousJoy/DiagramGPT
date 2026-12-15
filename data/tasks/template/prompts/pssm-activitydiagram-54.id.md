Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 17 elemen dan 11 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Deferred003_Tester$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. AcceptEventAction "Accept(Start)" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin "tester" (di dalam E4)
E6. ReadStructuralFeatureAction "read(testable)" (di dalam E1)
E7. InputPin "tester" (di dalam E6)
E8. OutputPin "target" (di dalam E6)
E9. ForkNode "ForkNode1" (di dalam E1)
E10. SendSignalAction "Send(Continue)" (di dalam E1)
E11. InputPin (tanpa label) (di dalam E10)
E12. SendSignalAction "Send(Continue)" (di dalam E1)
E13. InputPin (tanpa label) (di dalam E12)
E14. SendSignalAction "Send(AnotherSignal)" (di dalam E1)
E15. InputPin (tanpa label) (di dalam E14)
E16. SendSignalAction "Send(Pending)" (di dalam E1)
E17. InputPin (tanpa label) (di dalam E16)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E4
R3. ObjectFlow dari E5 ke E7
R4. ObjectFlow dari E8 ke E9
R5. ControlFlow dari E10 ke E12
R6. ObjectFlow dari E9 ke E11
R7. ObjectFlow dari E9 ke E13
R8. ControlFlow dari E12 ke E14
R9. ObjectFlow dari E9 ke E15
R10. ObjectFlow dari E9 ke E17
R11. ControlFlow dari E14 ke E16
