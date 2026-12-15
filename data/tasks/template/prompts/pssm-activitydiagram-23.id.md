Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 11 elemen dan 5 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "TrasnsitionExecutionAlgorithm_Tester$behavior$1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. AcceptEventAction "Wait(Start)" (di dalam E1)
E4. SendSignalAction "Send(Continue)" (di dalam E1)
E5. InputPin "test" (di dalam E4)
E6. ReadSelfAction "this" (di dalam E1)
E7. OutputPin "this" (di dalam E6)
E8. ReadStructuralFeatureAction "Read(testable)" (di dalam E1)
E9. InputPin "target" (di dalam E8)
E10. OutputPin "value" (di dalam E8)
E11. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E6
R3. ObjectFlow dari E10 ke E5
R4. ObjectFlow dari E7 ke E9
R5. ControlFlow dari E4 ke E11
