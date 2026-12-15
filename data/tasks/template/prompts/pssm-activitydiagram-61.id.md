Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 31 elemen dan 13 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "exit"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "this" (di dalam E3)
E5. CallOperationAction "Call(trace)" (di dalam E1)
E6. InputPin "segment" (di dalam E5)
E7. InputPin "target" (di dalam E5)
E8. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E9. CallBehaviorAction "call('concat')" (di dalam E1)
E10. InputPin "x" (di dalam E9)
E11. InputPin "y" (di dalam E9)
E12. OutputPin "result" (di dalam E9)
E13. ValueSpecificationAction "S1(exit)" (di dalam E1)
E14. OutputPin "value" (di dalam E13)
E15. CallBehaviorAction "call('concat')" (di dalam E1)
E16. InputPin "x" (di dalam E15)
E17. InputPin "y" (di dalam E15)
E18. OutputPin "result" (di dalam E15)
E19. CallBehaviorAction "call(format)" (di dalam E1)
E20. InputPin "input" (di dalam E19)
E21. InputPin "value" (di dalam E19)
E22. OutputPin (tanpa label) (di dalam E19)
E23. CallBehaviorAction "call(format)" (di dalam E1)
E24. InputPin "input" (di dalam E23)
E25. InputPin "value" (di dalam E23)
E26. OutputPin (tanpa label) (di dalam E23)
E27. ValueSpecificationAction "true" (di dalam E1)
E28. OutputPin "value" (di dalam E27)
E29. ForkNode "ForkNode1" (di dalam E1)
E30. ActivityParameterNode "p1" (di dalam E1)
E31. ActivityParameterNode "p2" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E5 ke E8
R3. ObjectFlow dari E4 ke E7
R4. ObjectFlow dari E31 ke E21
R5. ObjectFlow dari E14 ke E16
R6. ObjectFlow dari E12 ke E17
R7. ObjectFlow dari E18 ke E6
R8. ObjectFlow dari E22 ke E11
R9. ObjectFlow dari E26 ke E10
R10. ObjectFlow dari E30 ke E25
R11. ObjectFlow dari E28 ke E29
R12. ObjectFlow dari E29 ke E20
R13. ObjectFlow dari E29 ke E24
