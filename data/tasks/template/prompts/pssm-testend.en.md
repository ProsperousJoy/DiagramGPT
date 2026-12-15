Draw the following UML diagram in UML XMI. It has 18 elements and 8 relationships.
Title: testEnd

Elements:
E1. Activity "testEnd"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadStructuralFeatureAction "read(test)" (inside E1)
E4. InputPin "target" (inside E3)
E5. OutputPin "value" (inside E3)
E6. ReadSelfAction "this" (inside E1)
E7. OutputPin "this" (inside E6)
E8. SendSignalAction "Send(End)" (inside E1)
E9. InputPin "target" (inside E8)
E10. InputPin "trace" (inside E8)
E11. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E12. ForkNode "ForkNode1" (inside E1)
E13. ReadStructuralFeatureAction "read(traceBuilder)" (inside E1)
E14. InputPin "this" (inside E13)
E15. OutputPin "builder" (inside E13)
E16. ReadStructuralFeatureAction "read(trace)" (inside E1)
E17. InputPin "builder" (inside E16)
E18. OutputPin "trace" (inside E16)

Relationships:
R1. ControlFlow from E2 to E6
R2. ObjectFlow from E7 to E12
R3. ObjectFlow from E5 to E9
R4. ControlFlow from E8 to E11
R5. ObjectFlow from E12 to E4
R6. ObjectFlow from E12 to E14
R7. ObjectFlow from E15 to E17
R8. ObjectFlow from E18 to E10
