Draw the following UML diagram in UML XMI. It has 11 elements and 6 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Standalone001_Test$factory"
E2. InitialNode "InitialNode1" (inside E1)
E3. CreateObjectAction "create(Standalone001_Test)" (inside E1)
E4. OutputPin "instance" (inside E3)
E5. ForkNode "ForkNode1" (inside E1)
E6. InputPin "target" (inside E1)
E7. InputPin "target" (inside E1)
E8. CallOperationAction "Call("Standalone001_Test")" (inside E1)
E9. OutputPin "result" (inside E8)
E10. InputPin "target" (inside E8)
E11. ActivityParameterNode "Return" (inside E1)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E5
R3. ObjectFlow from E5 to E6
R4. ObjectFlow from E5 to E7
R5. ObjectFlow from E5 to E10
R6. ObjectFlow from E9 to E11
