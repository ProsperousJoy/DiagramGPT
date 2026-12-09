Draw the following UML diagram in UML XMI. It has 10 elements and 4 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "doActivity"
E2. InitialNode "InitialNode1" (inside E1)
E3. AcceptEventAction "accept(Continue)" (inside E1)
E4. ReadSelfAction "this" (inside E1)
E5. OutputPin (no label) (inside E4)
E6. CallOperationAction "call('trace')" (inside E1)
E7. InputPin "segment" (inside E6)
E8. InputPin "target" (inside E6)
E9. ValueSpecificationAction "S1.2(doActivity)" (inside E1)
E10. OutputPin (no label) (inside E9)

Relationships:
R1. ControlFlow from E3 to E4
R2. ControlFlow from E2 to E3
R3. ObjectFlow from E5 to E8
R4. ObjectFlow from E10 to E7
