Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 19 elemen dan 13 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "doActivity"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "target" (di dalam E3)
E5. SendSignalAction "send(anotherSignal)" (di dalam E1)
E6. InputPin "target" (di dalam E5)
E7. AcceptEventAction "accept(anotherSignal)" (di dalam E1)
E8. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E9. ForkNode "ForkNode2" (di dalam E1)
E10. CallOperationAction "call('trace')" (di dalam E1)
E11. InputPin "segment" (di dalam E10)
E12. InputPin "target" (di dalam E10)
E13. ValueSpecificationAction "S2(doActivity-AnotherSignal)" (di dalam E1)
E14. OutputPin (tanpa label) (di dalam E13)
E15. AcceptEventAction "accept(Continue)" (di dalam E1)
E16. ForkNode "ForkNode3" (di dalam E1)
E17. MergeNode "MergeNode1" (di dalam E1)
E18. ValueSpecificationAction "S2(doActivity-Continue)" (di dalam E1)
E19. OutputPin (tanpa label) (di dalam E18)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E9
R3. ControlFlow dari E5 ke E16
R4. ControlFlow dari E7 ke E13
R5. ObjectFlow dari E9 ke E6
R6. ObjectFlow dari E9 ke E12
R7. ControlFlow dari E10 ke E8
R8. ObjectFlow dari E14 ke E17
R9. ControlFlow dari E16 ke E7
R10. ControlFlow dari E16 ke E15
R11. ObjectFlow dari E17 ke E11
R12. ControlFlow dari E15 ke E18
R13. ObjectFlow dari E19 ke E17
