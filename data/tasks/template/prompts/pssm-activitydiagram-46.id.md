Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 17 elemen dan 9 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "doActivity"
E2. ReadSelfAction "this" (di dalam E1)
E3. OutputPin "target" (di dalam E2)
E4. ForkNode "ForkNode1" (di dalam E1)
E5. CallOperationAction "call(trace)" (di dalam E1)
E6. InputPin "segment" (di dalam E5)
E7. InputPin "target" (di dalam E5)
E8. ValueSpecificationAction "S1(doActivityPartI)" (di dalam E1)
E9. OutputPin (tanpa label) (di dalam E8)
E10. CallOperationAction "call(trace)" (di dalam E1)
E11. InputPin "segment" (di dalam E10)
E12. InputPin "target" (di dalam E10)
E13. AcceptEventAction "accept(Continue)" (di dalam E1)
E14. ValueSpecificationAction "S1(doActivityPartII)" (di dalam E1)
E15. OutputPin (tanpa label) (di dalam E14)
E16. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E17. InitialNode "InitialNode1" (di dalam E1)

Hubungan:
R1. ObjectFlow dari E3 ke E4
R2. ObjectFlow dari E4 ke E7
R3. ObjectFlow dari E9 ke E6
R4. ObjectFlow dari E4 ke E12
R5. ControlFlow dari E5 ke E13
R6. ControlFlow dari E13 ke E10
R7. ObjectFlow dari E15 ke E11
R8. ControlFlow dari E10 ke E16
R9. ControlFlow dari E17 ke E2
