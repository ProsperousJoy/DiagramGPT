Draw the following UML diagram in UML XMI. It has 23 elements and 28 relationships.
Title: ActivityDiagram_Online Shopping

Elements:
E1. Activity "Onlie Shopping"
E2. OpaqueAction "Search Items" (inside E1)
E3. OpaqueAction "Browse Items" (inside E1)
E4. OpaqueAction "Add to Shopping Cart" (inside E1)
E5. OpaqueAction "View Shopping Cart" (inside E1)
E6. OpaqueAction "Update Shopping Cart" (inside E1)
E7. OpaqueAction "Checkout" (inside E1)
E8. DecisionNode "DecisionNode9" (inside E1)
E9. InitialNode "InitialNode10" (inside E1)
E10. DecisionNode "DecisionNode12" (inside E1)
E11. DecisionNode "DecisionNode13" (inside E1)
E12. DecisionNode "DecisionNode14" (inside E1)
E13. OpaqueAction "View Item" (inside E1)
E14. DecisionNode "DecisionNode16" (inside E1)
E15. DecisionNode "DecisionNode26" (inside E1)
E16. DecisionNode "DecisionNode30" (inside E1)
E17. DecisionNode "DecisionNode31" (inside E1)
E18. DecisionNode "DecisionNode32" (inside E1)
E19. DecisionNode "DecisionNode33" (inside E1)
E20. AcceptEventAction "Proceed to Checkout" (inside E1)
E21. ActivityFinalNode "ActivityFinalNode45" (inside E1)
E22. AcceptEventAction "Check Shopping Cart" (inside E1)
E23. DecisionNode "DecisionNode52" (inside E1)

Relationships:
R1. ControlFlow from E9 to E8
R2. ControlFlow from E8 to E10
R3. ControlFlow from E10 to E2
R4. ControlFlow from E2 to E12
R5. ControlFlow from E12 to E14
R6. ControlFlow from E3 to E14
R7. ControlFlow from E8 to E11
R8. ControlFlow from E11 to E3
R9. ControlFlow from E14 to E13
R10. ControlFlow from E15 to E10
R11. ControlFlow from E15 to E11
R12. ControlFlow from E15 to E4
R13. ControlFlow from E4 to E16
R14. ControlFlow from E16 to E17
R15. ControlFlow from E17 to E5
R16. ControlFlow from E5 to E18
R17. ControlFlow from E18 to E6
R18. ControlFlow from E6 to E16
R19. ControlFlow from E16 to E19
R20. ControlFlow from E18 to E19
R21. ControlFlow from E20 to E23
R22. ControlFlow from E23 to E7
R23. ControlFlow from E7 to E21
R24. ControlFlow from E19 to E8
R25. ControlFlow from E22 to E17
R26. ControlFlow from E13 to E15
R27. ControlFlow from E18 to E23
R28. ControlFlow from E12 to E8
