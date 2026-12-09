Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 17 elemen dan 9 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "doActivity"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadSelfAction "this" (di dalam E1)
E4. OutputPin "target" (di dalam E3)
E5. ForkNode "ForkNode1" (di dalam E1)
E6. CallOperationAction "call(trace)" (di dalam E1)
E7. InputPin "segment" (di dalam E6)
E8. InputPin "target" (di dalam E6)
E9. ValueSpecificationAction "S1(doActivityPartI)" (di dalam E1)
E10. OutputPin (tanpa label) (di dalam E9)
E11. CallOperationAction "call(trace)" (di dalam E1)
E12. InputPin "segment" (di dalam E11)
E13. InputPin "target" (di dalam E11)
E14. AcceptEventAction "accept(Continue)" (di dalam E1)
E15. ValueSpecificationAction "S1(doActivityPartII)" (di dalam E1)
E16. OutputPin (tanpa label) (di dalam E15)
E17. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ObjectFlow dari E4 ke E5
R3. ObjectFlow dari E5 ke E8
R4. ObjectFlow dari E5 ke E13
R5. ControlFlow dari E6 ke E14
R6. ControlFlow dari E14 ke E11
R7. ObjectFlow dari E16 ke E12
R8. ControlFlow dari E11 ke E17
R9. ObjectFlow dari E10 ke E7
