Draw the following UML diagram in UML XMI. It has 18 elements and 10 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "doActivity"
E2. InitialNode "InitialNode1" (inside E1)
E3. AcceptEventAction "accept(AnotherSignal)" (inside E1)
E4. ReadSelfAction "this" (inside E1)
E5. OutputPin "target" (inside E4)
E6. CallOperationAction "call('trace')" (inside E1)
E7. InputPin "segment" (inside E6)
E8. InputPin "target" (inside E6)
E9. ValueSpecificationAction "S2(doActivityPartI)" (inside E1)
E10. OutputPin (no label) (inside E9)
E11. ForkNode "ForkNode1" (inside E1)
E12. AcceptEventAction "accept(pending)" (inside E1)
E13. CallOperationAction "call('trace')" (inside E1)
E14. InputPin "segment" (inside E13)
E15. InputPin "target" (inside E13)
E16. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E17. ValueSpecificationAction "S2(doActivityPartII)" (inside E1)
E18. OutputPin (no label) (inside E17)

Relationships:
R1. ControlFlow from E2 to E3
R2. ControlFlow from E3 to E4
R3. ObjectFlow from E10 to E7
R4. ObjectFlow from E5 to E11
R5. ObjectFlow from E11 to E8
R6. ControlFlow from E6 to E12
R7. ControlFlow from E12 to E13
R8. ObjectFlow from E11 to E15
R9. ControlFlow from E13 to E16
R10. ObjectFlow from E18 to E14
