Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 10 hubungan.
Judul: ActivityDiagram

Elemen:
E1. Activity "doActivity"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. AcceptEventAction "accept(AnotherSignal)" (di dalam E1)
E4. ReadSelfAction "this" (di dalam E1)
E5. OutputPin "target" (di dalam E4)
E6. CallOperationAction "call('trace')" (di dalam E1)
E7. InputPin "segment" (di dalam E6)
E8. InputPin "target" (di dalam E6)
E9. ValueSpecificationAction "S2(doActivityPartI)" (di dalam E1)
E10. OutputPin (tanpa label) (di dalam E9)
E11. ForkNode "ForkNode1" (di dalam E1)
E12. AcceptEventAction "accept(pending)" (di dalam E1)
E13. CallOperationAction "call('trace')" (di dalam E1)
E14. InputPin "segment" (di dalam E13)
E15. InputPin "target" (di dalam E13)
E16. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E17. ValueSpecificationAction "S2(doActivityPartII)" (di dalam E1)
E18. OutputPin (tanpa label) (di dalam E17)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E4
R3. ObjectFlow dari E10 ke E7
R4. ObjectFlow dari E5 ke E11
R5. ObjectFlow dari E11 ke E8
R6. ControlFlow dari E6 ke E12
R7. ControlFlow dari E12 ke E13
R8. ObjectFlow dari E11 ke E15
R9. ControlFlow dari E13 ke E16
R10. ObjectFlow dari E18 ke E14
