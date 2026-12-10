Draw the following UML diagram in UML XMI. It has 11 elements and 4 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Behavior001_SemanticTest$method$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "this" (inside E3)
E5. AddStructuralFeatureValueAction "write(name)" (inside E1)
E6. InputPin "target" (inside E5)
E7. InputPin "value" (inside E5)
E8. OutputPin "result" (inside E5)
E9. ValueSpecificationAction "name" (inside E1)
E10. OutputPin "value" (inside E9)
E11. ActivityParameterNode "return" (inside E1)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E6
R3. ObjectFlow from E8 to E11
R4. ObjectFlow from E10 to E7
