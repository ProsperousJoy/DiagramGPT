Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 23 elemen dan 9 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "effect"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "this" (di dalam E3)
E5. CallOperationAction "Call(trace)" (di dalam E1)
E6. InputPin "segment" (di dalam E5)
E7. InputPin "target" (di dalam E5)
E8. ValueSpecificationAction "S1(entry)" (di dalam E1)
E9. OutputPin "value" (di dalam E8)
E10. ValueSpecificationAction "output" (di dalam E1)
E11. OutputPin "value" (di dalam E10)
E12. CallBehaviorAction "call(concat)" (di dalam E1)
E13. InputPin "x" (di dalam E12)
E14. InputPin "y" (di dalam E12)
E15. OutputPin "result" (di dalam E12)
E16. ForkNode "ForkNode1" (di dalam E1)
E17. CallBehaviorAction "format" (di dalam E1)
E18. InputPin "input" (di dalam E17)
E19. InputPin "value" (di dalam E17)
E20. OutputPin (tanpa label) (di dalam E17)
E21. ValueSpecificationAction "false" (di dalam E1)
E22. OutputPin "value" (di dalam E21)
E23. ActivityParameterNode "return" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E7
R3. ObjectFlow dari E9 ke E13
R4. ObjectFlow dari E15 ke E6
R5. ObjectFlow dari E11 ke E16
R6. ObjectFlow dari E16 ke E19
R7. ObjectFlow dari E16 ke E23
R8. ObjectFlow dari E20 ke E14
R9. ObjectFlow dari E22 ke E18
