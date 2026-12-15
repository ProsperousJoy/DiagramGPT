Draw the following UML diagram in UML XMI. It has 17 elements and 9 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "doActivity"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "target" (inside E3)
E5. ForkNode "ForkNode1" (inside E1)
E6. CallOperationAction "call(trace)" (inside E1)
E7. InputPin "segment" (inside E6)
E8. InputPin "target" (inside E6)
E9. ValueSpecificationAction "S1(doActivityPartI)" (inside E1)
E10. OutputPin (no label) (inside E9)
E11. CallOperationAction "call(trace)" (inside E1)
E12. InputPin "segment" (inside E11)
E13. InputPin "target" (inside E11)
E14. AcceptEventAction "accept(Continue)" (inside E1)
E15. ValueSpecificationAction "S1(doActivityPartII)" (inside E1)
E16. OutputPin (no label) (inside E15)
E17. ActivityFinalNode "ActivityFinalNode1" (inside E1)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E5
R3. ObjectFlow from E5 to E8
R4. ObjectFlow from E10 to E7
R5. ObjectFlow from E5 to E13
R6. ControlFlow from E6 to E14
R7. ControlFlow from E14 to E11
R8. ObjectFlow from E16 to E12
R9. ControlFlow from E11 to E17
