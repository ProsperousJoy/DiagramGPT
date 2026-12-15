Draw the following UML diagram in UML XMI. It has 6 elements and 2 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "increment"
E2. InitialNode "InitialNode1" (inside E1)
E3. CallOperationAction "increment" (inside E1)
E4. InputPin "target" (inside E3)
E5. ReadSelfAction "this" (inside E1)
E6. OutputPin "target" (inside E5)

Relationships:
R1. ObjectFlow from E6 to E4
R2. ControlFlow from E2 to E5
