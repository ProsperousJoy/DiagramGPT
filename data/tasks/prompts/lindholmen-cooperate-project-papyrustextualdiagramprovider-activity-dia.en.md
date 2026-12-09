Draw the following UML diagram in UML XMI. It has 12 elements and 12 relationships.
Title: Activity Diagram

Elements:
E1. Activity "Activity1"
E2. InitialNode "Start" (inside E1)
E3. ForkNode (no label) (inside E1)
E4. DecisionNode (no label) (inside E1)
E5. OpaqueAction "Get Actuall Position" (inside E1)
E6. OpaqueAction "Destination Input" (inside E1)
E7. OpaqueAction "Calculate Routes" (inside E1)
E8. JoinNode (no label) (inside E1)
E9. OpaqueAction "Calculate Routes" (inside E1)
E10. OpaqueAction "Return Route" (inside E1)
E11. ActivityFinalNode "Ziel" (inside E1)
E12. MergeNode (no label) (inside E1)

Relationships:
R1. ControlFlow from E2 to E3
R2. ControlFlow from E3 to E5
R3. ControlFlow from E3 to E6
R4. ControlFlow from E6 to E4
R5. ControlFlow from E4 to E7
R6. ControlFlow from E5 to E8
R7. ControlFlow from E8 to E9
R8. ControlFlow from E9 to E10
R9. ControlFlow from E10 to E11
R10. ControlFlow from E4 to E12
R11. ControlFlow from E7 to E12
R12. ControlFlow from E12 to E8
