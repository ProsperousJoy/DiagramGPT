Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 14 elemen dan 5 hubungan.
Judul: countLowerThan5

Elemen:
E1. Activity "countLowerThan5"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ValueSpecificationAction "5" (di dalam E1)
E4. OutputPin "value" (di dalam E3)
E5. ReadSelfAction "this" (di dalam E1)
E6. OutputPin "t" (di dalam E5)
E7. ReadStructuralFeatureAction "Read(count)" (di dalam E1)
E8. OutputPin "count" (di dalam E7)
E9. InputPin "target" (di dalam E7)
E10. CallBehaviorAction (tanpa label) (di dalam E1)
E11. InputPin "x" (di dalam E10)
E12. InputPin "y" (di dalam E10)
E13. OutputPin "result" (di dalam E10)
E14. ActivityParameterNode "verdict" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E5
R2. ObjectFlow dari E6 ke E9
R3. ObjectFlow dari E8 ke E11
R4. ObjectFlow dari E4 ke E12
R5. ObjectFlow dari E13 ke E14
