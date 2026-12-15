Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 18 elemen dan 18 hubungan.
Judul: NewDiagram

Elemen:
E1. Activity "Activity1"
E2. InitialNode "InitialNode1" (di dalam E1)
E3. ActivityFinalNode "ActivityFinalNode1" (di dalam E1)
E4. DecisionNode "DecisionNode1" (di dalam E1)
E5. MergeNode "MergeNode1" (di dalam E1)
E6. JoinNode "JoinNode1" (di dalam E1)
E7. ForkNode "ForkNode1" (di dalam E1)
E8. OpaqueAction "A" (di dalam E1)
E9. OpaqueAction "HalloWelt" (di dalam E1)
E10. OpaqueAction "unspecified" (di dalam E1)
E11. OpaqueAction "HalloWelt" (di dalam E1)
E12. OpaqueAction "E" (di dalam E1)
E13. ForkNode "ForkNode2" (di dalam E1)
E14. ForkNode "ForkNode3" (di dalam E1)
E15. DecisionNode "DecisionNode2" (di dalam E1)
E16. OpaqueAction "OpaqueAction1" (di dalam E1)
E17. DecisionNode "DecisionNode3" (di dalam E1)
E18. OpaqueAction "OpaqueAction2" (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E4
R2. ControlFlow dari E4 ke E8
R3. ControlFlow dari E4 ke E7
R4. ControlFlow dari E7 ke E9
R5. ControlFlow dari E7 ke E10
R6. ControlFlow dari E9 ke E6
R7. ControlFlow dari E10 ke E11
R8. ControlFlow dari E11 ke E6
R9. ControlFlow dari E6 ke E5
R10. ControlFlow dari E8 ke E5
R11. ControlFlow dari E17 ke E12
R12. ControlFlow dari E12 ke E15
R13. ControlFlow dari E15 ke E16
R14. ControlFlow dari E16 ke E3
R15. ControlFlow dari E15 ke E3 "a"
R16. ControlFlow dari E5 ke E17
R17. ControlFlow dari E17 ke E18
R18. ControlFlow dari E18 ke E3
