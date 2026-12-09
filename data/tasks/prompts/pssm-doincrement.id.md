Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 23 elemen dan 11 hubungan.
Judul: doIncrement

Elemen:
E1. Activity "doIncrement"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "t" (di dalam E3)
E5. ReadStructuralFeatureAction "Read(count)" (di dalam E1)
E6. InputPin "target" (di dalam E5)
E7. OutputPin "count" (di dalam E5)
E8. ForkNode "ForkNode1" (di dalam E1)
E9. AddStructuralFeatureValueAction "Write(count)" (di dalam E1)
E10. InputPin "value" (di dalam E9)
E11. InputPin "target" (di dalam E9)
E12. ValueSpecificationAction "1" (di dalam E1)
E13. OutputPin "value" (di dalam E12)
E14. CallBehaviorAction (tanpa label) (di dalam E1)
E15. InputPin "x" (di dalam E14)
E16. InputPin "y" (di dalam E14)
E17. OutputPin "result" (di dalam E14)
E18. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E19. CallOperationAction "Call(trace)" (di dalam E1)
E20. InputPin "segment" (di dalam E19)
E21. InputPin "target" (di dalam E19)
E22. ValueSpecificationAction "T3" (di dalam E1)
E23. OutputPin "value" (di dalam E22)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E8
R3. ObjectFlow dari E8 ke E6
R4. ObjectFlow dari E8 ke E11
R5. ObjectFlow dari E7 ke E15
R6. ObjectFlow dari E13 ke E16
R7. ObjectFlow dari E17 ke E10
R8. ControlFlow dari E9 ke E19
R9. ObjectFlow dari E8 ke E21
R10. ControlFlow dari E19 ke E18
R11. ObjectFlow dari E23 ke E20
