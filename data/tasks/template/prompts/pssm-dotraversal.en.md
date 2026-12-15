Draw the following UML diagram in UML XMI. It has 10 elements and 4 relationships.
Title: doTraversal

Elements:
E1. Activity "doTraversal"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "this" (inside E3)
E5. CallOperationAction "Call(trace)" (inside E1)
E6. InputPin "segment" (inside E5)
E7. InputPin "target" (inside E5)
E8. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E9. ValueSpecificationAction "T1(effect)" (inside E1)
E10. OutputPin "value" (inside E9)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E7
R3. ControlFlow from E5 to E8
R4. ObjectFlow from E10 to E6
