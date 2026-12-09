Draw the following UML diagram in UML XMI. It has 13 elements and 5 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Transition022_Test$method$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. CallBehaviorAction "Call(Target constructor)" (inside E1)
E4. OutputPin "return" (inside E3)
E5. ReadSelfAction "this" (inside E1)
E6. OutputPin "this" (inside E5)
E7. AddStructuralFeatureValueAction "write(count)" (inside E1)
E8. InputPin "target" (inside E7)
E9. InputPin "value" (inside E7)
E10. OutputPin "target" (inside E7)
E11. ValueSpecificationAction "0" (inside E1)
E12. OutputPin "value" (inside E11)
E13. ActivityParameterNode "this" (inside E1)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E6 to E8
R3. ControlFlow from E3 to E5
R4. ObjectFlow from E10 to E13
R5. ObjectFlow from E12 to E9
