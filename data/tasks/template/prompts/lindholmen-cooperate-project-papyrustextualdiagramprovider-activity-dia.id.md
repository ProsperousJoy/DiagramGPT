Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 12 elemen dan 12 hubungan.
Judul: Activity Diagram

Elemen:
E1. Activity "Activity1"
E2. InitialNode "Start" (di dalam E1)
E3. ForkNode (tanpa label) (di dalam E1)
E4. DecisionNode (tanpa label) (di dalam E1)
E5. OpaqueAction "Get Actuall Position" (di dalam E1)
E6. OpaqueAction "Destination Input" (di dalam E1)
E7. OpaqueAction "Calculate Routes" (di dalam E1)
E8. JoinNode (tanpa label) (di dalam E1)
E9. OpaqueAction "Calculate Routes" (di dalam E1)
E10. OpaqueAction "Return Route" (di dalam E1)
E11. ActivityFinalNode "Ziel" (di dalam E1)
E12. MergeNode (tanpa label) (di dalam E1)

Hubungan:
R1. ControlFlow dari E2 ke E3
R2. ControlFlow dari E3 ke E5
R3. ControlFlow dari E3 ke E6
R4. ControlFlow dari E6 ke E4
R5. ControlFlow dari E4 ke E7
R6. ControlFlow dari E5 ke E8
R7. ControlFlow dari E8 ke E9
R8. ControlFlow dari E9 ke E10
R9. ControlFlow dari E10 ke E11
R10. ControlFlow dari E4 ke E12
R11. ControlFlow dari E7 ke E12
R12. ControlFlow dari E12 ke E8
