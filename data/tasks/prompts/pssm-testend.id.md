Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 8 hubungan.
Judul: testEnd

Elemen:
E1. Activity "testEnd"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ReadStructuralFeatureAction "read(test)" (di dalam E1)
E4. InputPin "target" (di dalam E3)
E5. OutputPin "value" (di dalam E3)
E6. ReadSelfAction "this" (di dalam E1)
E7. OutputPin "this" (di dalam E6)
E8. SendSignalAction "Send(End)" (di dalam E1)
E9. InputPin "target" (di dalam E8)
E10. InputPin "trace" (di dalam E8)
E11. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E12. ForkNode "ForkNode1" (di dalam E1)
E13. ReadStructuralFeatureAction "read(traceBuilder)" (di dalam E1)
E14. InputPin "this" (di dalam E13)
E15. OutputPin "builder" (di dalam E13)
E16. ReadStructuralFeatureAction "read(trace)" (di dalam E1)
E17. InputPin "builder" (di dalam E16)
E18. OutputPin "trace" (di dalam E16)

Hubungan:
R1. ControlFlow dari E2 ke E6
R2. ObjectFlow dari E7 ke E12
R3. ObjectFlow dari E5 ke E9
R4. ControlFlow dari E8 ke E11
R5. ObjectFlow dari E12 ke E4
R6. ObjectFlow dari E12 ke E14
R7. ObjectFlow dari E15 ke E17
R8. ObjectFlow dari E18 ke E10
