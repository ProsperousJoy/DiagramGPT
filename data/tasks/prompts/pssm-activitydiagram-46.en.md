Draw the following UML diagram in UML XMI. It has 17 elements and 9 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "doActivity"
E2. ReadSelfAction "this" (inside E1)
E3. OutputPin "target" (inside E2)
E4. ForkNode "ForkNode1" (inside E1)
E5. CallOperationAction "call(trace)" (inside E1)
E6. InputPin "segment" (inside E5)
E7. InputPin "target" (inside E5)
E8. ValueSpecificationAction "S1(doActivityPartI)" (inside E1)
E9. OutputPin (no label) (inside E8)
E10. CallOperationAction "call(trace)" (inside E1)
E11. InputPin "segment" (inside E10)
E12. InputPin "target" (inside E10)
E13. AcceptEventAction "accept(Continue)" (inside E1)
E14. ValueSpecificationAction "S1(doActivityPartII)" (inside E1)
E15. OutputPin (no label) (inside E14)
E16. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E17. InitialNode "InitialNode1" (inside E1)

Relationships:
R1. ObjectFlow from E3 to E4
R2. ObjectFlow from E4 to E7
R3. ObjectFlow from E9 to E6
R4. ObjectFlow from E4 to E12
R5. ControlFlow from E5 to E13
R6. ControlFlow from E13 to E10
R7. ObjectFlow from E15 to E11
R8. ControlFlow from E10 to E16
R9. ControlFlow from E17 to E2
