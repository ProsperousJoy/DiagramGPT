Draw the following UML diagram in UML XMI. It has 6 elements and 2 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "effect"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "target" (inside E3)
E5. CallOperationAction "call(init)" (inside E1)
E6. InputPin "target" (inside E5)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E6
