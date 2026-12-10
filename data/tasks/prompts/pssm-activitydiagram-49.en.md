Draw the following UML diagram in UML XMI. It has 15 elements and 6 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "entry"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "this" (inside E3)
E5. ForkNode "ForkNode1" (inside E1)
E6. CallOperationAction "Call(updateBalance)" (inside E1)
E7. InputPin "value" (inside E6)
E8. InputPin "target" (inside E6)
E9. CallOperationAction "Call(trace)" (inside E1)
E10. InputPin "segment" (inside E9)
E11. InputPin "target" (inside E9)
E12. ValueSpecificationAction "100" (inside E1)
E13. OutputPin "value" (inside E12)
E14. ValueSpecificationAction "S1.2(entry)" (inside E1)
E15. OutputPin "value" (inside E14)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E5
R3. ObjectFlow from E5 to E8
R4. ObjectFlow from E5 to E11
R5. ObjectFlow from E15 to E10
R6. ObjectFlow from E13 to E7
