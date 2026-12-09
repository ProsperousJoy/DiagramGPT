Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 15 elemen dan 9 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "Deferred004_Tester_A$behavior$1"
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
E12. SendSignalAction "Send(Pending)" (di dalam E1)
E13. InputPin (tanpa label) (di dalam E12)
E14. SendSignalAction "Send(AnotherSignal)" (di dalam E1)
E15. InputPin (tanpa label) (di dalam E14)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E4
R3. ObjectFlow dari E5 ke E7
R4. ObjectFlow dari E8 ke E9
R5. ObjectFlow dari E9 ke E11
R6. ObjectFlow dari E9 ke E13
R7. ObjectFlow dari E9 ke E15
R8. ControlFlow dari E10 ke E12
R9. ControlFlow dari E12 ke E14
