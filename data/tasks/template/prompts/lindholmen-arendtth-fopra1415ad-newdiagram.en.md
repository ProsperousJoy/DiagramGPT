Draw the following UML diagram in UML XMI. It has 18 elements and 18 relationships.
Title: NewDiagram

Elements:
E1. Activity "Activity1"
E2. InitialNode "InitialNode1" (inside E1)
E3. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E4. DecisionNode "DecisionNode1" (inside E1)
E5. MergeNode "MergeNode1" (inside E1)
E6. JoinNode "JoinNode1" (inside E1)
E7. ForkNode "ForkNode1" (inside E1)
E8. OpaqueAction "A" (inside E1)
E9. OpaqueAction "HalloWelt" (inside E1)
E10. OpaqueAction "unspecified" (inside E1)
E11. OpaqueAction "HalloWelt" (inside E1)
E12. OpaqueAction "E" (inside E1)
E13. ForkNode "ForkNode2" (inside E1)
E14. ForkNode "ForkNode3" (inside E1)
E15. DecisionNode "DecisionNode2" (inside E1)
E16. OpaqueAction "OpaqueAction1" (inside E1)
E17. DecisionNode "DecisionNode3" (inside E1)
E18. OpaqueAction "OpaqueAction2" (inside E1)

Relationships:
R1. ControlFlow from E2 to E4
R2. ControlFlow from E4 to E8
R3. ControlFlow from E4 to E7
R4. ControlFlow from E7 to E9
R5. ControlFlow from E7 to E10
R6. ControlFlow from E9 to E6
R7. ControlFlow from E10 to E11
R8. ControlFlow from E11 to E6
R9. ControlFlow from E6 to E5
R10. ControlFlow from E8 to E5
R11. ControlFlow from E17 to E12
R12. ControlFlow from E12 to E15
R13. ControlFlow from E15 to E16
R14. ControlFlow from E16 to E3
R15. ControlFlow from E15 to E3 "a"
R16. ControlFlow from E5 to E17
R17. ControlFlow from E17 to E18
R18. ControlFlow from E18 to E3
