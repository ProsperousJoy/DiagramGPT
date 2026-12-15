Gambarlah diagram UML berikut dalam UML XMI. Diagram ini memiliki 23 elemen dan 28 hubungan.
Judul: ActivityDiagram_Online Shopping

Elemen:
E1. Activity "Onlie Shopping"
E2. OpaqueAction "Search Items" (di dalam E1)
E3. OpaqueAction "Browse Items" (di dalam E1)
E4. OpaqueAction "Add to Shopping Cart" (di dalam E1)
E5. OpaqueAction "View Shopping Cart" (di dalam E1)
E6. OpaqueAction "Update Shopping Cart" (di dalam E1)
E7. OpaqueAction "Checkout" (di dalam E1)
E8. DecisionNode "DecisionNode9" (di dalam E1)
E9. InitialNode "InitialNode10" (di dalam E1)
E10. DecisionNode "DecisionNode12" (di dalam E1)
E11. DecisionNode "DecisionNode13" (di dalam E1)
E12. DecisionNode "DecisionNode14" (di dalam E1)
E13. OpaqueAction "View Item" (di dalam E1)
E14. DecisionNode "DecisionNode16" (di dalam E1)
E15. DecisionNode "DecisionNode26" (di dalam E1)
E16. DecisionNode "DecisionNode30" (di dalam E1)
E17. DecisionNode "DecisionNode31" (di dalam E1)
E18. DecisionNode "DecisionNode32" (di dalam E1)
E19. DecisionNode "DecisionNode33" (di dalam E1)
E20. AcceptEventAction "Proceed to Checkout" (di dalam E1)
E21. ActivityFinalNode "ActivityFinalNode45" (di dalam E1)
E22. AcceptEventAction "Check Shopping Cart" (di dalam E1)
E23. DecisionNode "DecisionNode52" (di dalam E1)

Hubungan:
R1. ControlFlow dari E9 ke E8
R2. ControlFlow dari E8 ke E10
R3. ControlFlow dari E10 ke E2
R4. ControlFlow dari E2 ke E12
R5. ControlFlow dari E12 ke E14
R6. ControlFlow dari E3 ke E14
R7. ControlFlow dari E8 ke E11
R8. ControlFlow dari E11 ke E3
R9. ControlFlow dari E14 ke E13
R10. ControlFlow dari E15 ke E10
R11. ControlFlow dari E15 ke E11
R12. ControlFlow dari E15 ke E4
R13. ControlFlow dari E4 ke E16
R14. ControlFlow dari E16 ke E17
R15. ControlFlow dari E17 ke E5
R16. ControlFlow dari E5 ke E18
R17. ControlFlow dari E18 ke E6
R18. ControlFlow dari E6 ke E16
R19. ControlFlow dari E16 ke E19
R20. ControlFlow dari E18 ke E19
R21. ControlFlow dari E20 ke E23
R22. ControlFlow dari E23 ke E7
R23. ControlFlow dari E7 ke E21
R24. ControlFlow dari E19 ke E8
R25. ControlFlow dari E22 ke E17
R26. ControlFlow dari E13 ke E15
R27. ControlFlow dari E18 ke E23
R28. ControlFlow dari E12 ke E8
