Draw the following UML diagram in UML XMI. It has 7 elements and 3 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Behavior002_Test$method$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. CallBehaviorAction "Call(Target constructor)" (inside E1)
E4. OutputPin "return" (inside E3)
E5. ReadSelfAction "this" (inside E1)
E6. OutputPin "this" (inside E5)
E7. ActivityParameterNode "this" (inside E1)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E6 to E7
R3. ControlFlow from E3 to E5
