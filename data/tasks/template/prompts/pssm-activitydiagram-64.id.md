Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 22 elemen dan 6 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "exit"
E2. CallBehaviorAction "call(ToString)" (di dalam E1)
E3. InputPin "x" (di dalam E2)
E4. OutputPin "result" (di dalam E2)
E5. CallBehaviorAction "call(concat)" (di dalam E1)
E6. InputPin "x" (di dalam E5)
E7. InputPin "y" (di dalam E5)
E8. OutputPin "result" (di dalam E5)
E9. ValueSpecificationAction "S1.1.1(exit)" (di dalam E1)
E10. OutputPin "value" (di dalam E9)
E11. ReadSelfAction "this" (di dalam E1)
E12. OutputPin "this" (di dalam E11)
E13. CallOperationAction "call(trace)" (di dalam E1)
E14. InputPin "segment" (di dalam E13)
E15. InputPin "target" (di dalam E13)
E16. CallBehaviorAction "call(format)" (di dalam E1)
E17. InputPin "input" (di dalam E16)
E18. InputPin "value" (di dalam E16)
E19. OutputPin (tanpa label) (di dalam E16)
E20. ValueSpecificationAction "true" (di dalam E1)
E21. OutputPin "value" (di dalam E20)
E22. ActivityParameterNode "Input('p1')" (di dalam E1)

Hubungan:
R1. ObjectFlow dari E22 ke E18
R2. ObjectFlow dari E10 ke E6
R3. ObjectFlow dari E8 ke E14
R4. ObjectFlow dari E12 ke E15
R5. ObjectFlow dari E19 ke E7
R6. ObjectFlow dari E21 ke E17
