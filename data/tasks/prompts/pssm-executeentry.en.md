Draw the following UML diagram in UML XMI. It has 10 elements and 4 relationships.
Title: executeEntry

Elements:
E1. Activity "entry"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "this" (inside E3)
E5. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E6. CallOperationAction "trace" (inside E1)
E7. InputPin "segment" (inside E6)
E8. InputPin "target" (inside E6)
E9. ValueSpecificationAction "S1(entry)" (inside E1)
E10. OutputPin "value" (inside E9)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E8
R3. ControlFlow from E6 to E5
R4. ObjectFlow from E10 to E7
