Draw the following UML diagram in UML XMI. It has 12 elements and 6 relationships.
Title: Target constructor

Elements:
E1. Activity "Target$method$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. CreateObjectAction "Create(TraceBuilder)" (inside E1)
E4. OutputPin "builder" (inside E3)
E5. ForkNode "ForkNode1" (inside E1)
E6. ReadSelfAction "this" (inside E1)
E7. OutputPin "this" (inside E6)
E8. AddStructuralFeatureValueAction "write(traceBuilder)" (inside E1)
E9. InputPin "this" (inside E8)
E10. InputPin "value" (inside E8)
E11. OutputPin "target" (inside E8)
E12. ActivityParameterNode "this" (inside E1)

Relationships:
R1. ControlFlow from E2 to E5
R2. ControlFlow from E5 to E3
R3. ControlFlow from E5 to E6
R4. ObjectFlow from E7 to E9
R5. ObjectFlow from E4 to E10
R6. ObjectFlow from E11 to E12
