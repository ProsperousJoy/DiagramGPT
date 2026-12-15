Draw the following UML diagram in UML XMI. It has 19 elements and 13 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "doActivity"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "target" (inside E3)
E5. SendSignalAction "send(anotherSignal)" (inside E1)
E6. InputPin "target" (inside E5)
E7. AcceptEventAction "accept(anotherSignal)" (inside E1)
E8. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E9. ForkNode "ForkNode2" (inside E1)
E10. CallOperationAction "call('trace')" (inside E1)
E11. InputPin "segment" (inside E10)
E12. InputPin "target" (inside E10)
E13. ValueSpecificationAction "S2(doActivity-AnotherSignal)" (inside E1)
E14. OutputPin (no label) (inside E13)
E15. AcceptEventAction "accept(Continue)" (inside E1)
E16. ForkNode "ForkNode3" (inside E1)
E17. MergeNode "MergeNode1" (inside E1)
E18. ValueSpecificationAction "S2(doActivity-Continue)" (inside E1)
E19. OutputPin (no label) (inside E18)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E9
R3. ControlFlow from E5 to E16
R4. ControlFlow from E7 to E13
R5. ObjectFlow from E9 to E6
R6. ObjectFlow from E9 to E12
R7. ControlFlow from E10 to E8
R8. ObjectFlow from E14 to E17
R9. ControlFlow from E16 to E7
R10. ControlFlow from E16 to E15
R11. ObjectFlow from E17 to E11
R12. ControlFlow from E15 to E18
R13. ObjectFlow from E19 to E17
