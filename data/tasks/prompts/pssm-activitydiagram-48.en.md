Draw the following UML diagram in UML XMI. It has 12 elements and 5 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "effect"
E2. InitialNode "InitialNode1" (inside E1)
E3. CallOperationAction "Call(initializeBalance)" (inside E1)
E4. InputPin "target" (inside E3)
E5. ReadSelfAction "this" (inside E1)
E6. OutputPin "this" (inside E5)
E7. ForkNode "ForkNode1" (inside E1)
E8. CallOperationAction "Call(trace)" (inside E1)
E9. InputPin "segment" (inside E8)
E10. InputPin "target" (inside E8)
E11. ValueSpecificationAction "T2(effect)" (inside E1)
E12. OutputPin "value" (inside E11)

Relationships:
R1. ControlFlow from E2 to E5
R2. ObjectFlow from E6 to E7
R3. ObjectFlow from E7 to E4
R4. ObjectFlow from E7 to E10
R5. ObjectFlow from E12 to E9
