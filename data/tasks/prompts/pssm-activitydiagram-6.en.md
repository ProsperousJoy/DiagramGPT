Draw the following UML diagram in UML XMI. It has 5 elements and 2 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "getTestTarget$method$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. CallBehaviorAction "Create and Start Test Target" (inside E1)
E4. OutputPin "result" (inside E3)
E5. ActivityParameterNode "return" (inside E1)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E5
