Draw the following UML diagram in UML XMI. It has 10 elements and 4 relationships.
Title: doEffect

Elements:
E1. Activity "effect"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "this" (inside E3)
E5. ValueSpecificationAction "T2(effect)" (inside E1)
E6. OutputPin "value" (inside E5)
E7. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E8. CallOperationAction "trace" (inside E1)
E9. InputPin "segment" (inside E8)
E10. InputPin "target" (inside E8)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E10
R3. ObjectFlow from E6 to E9
R4. ControlFlow from E8 to E7
