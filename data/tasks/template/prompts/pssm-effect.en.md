Draw the following UML diagram in UML XMI. It has 10 elements and 4 relationships.
Title: effect

Elements:
E1. Activity "effect"
E2. InitialNode "InitialNode1" (inside E1)
E3. CallBehaviorAction "call('p$method$1')" (inside E1)
E4. ValueSpecificationAction ""Call('op')"" (inside E1)
E5. OutputPin "value" (inside E4)
E6. ReadSelfAction "this" (inside E1)
E7. OutputPin "this" (inside E6)
E8. CallOperationAction "call(trace)" (inside E1)
E9. InputPin "segment" (inside E8)
E10. InputPin "target" (inside E8)

Relationships:
R1. ControlFlow from E2 to E3
R2. ControlFlow from E3 to E6
R3. ObjectFlow from E5 to E9
R4. ObjectFlow from E7 to E10
