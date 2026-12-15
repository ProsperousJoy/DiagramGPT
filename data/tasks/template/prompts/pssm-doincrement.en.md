Draw the following UML diagram in UML XMI. It has 23 elements and 11 relationships.
Title: doIncrement

Elements:
E1. Activity "doIncrement"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "t" (inside E3)
E5. ReadStructuralFeatureAction "Read(count)" (inside E1)
E6. InputPin "target" (inside E5)
E7. OutputPin "count" (inside E5)
E8. ForkNode "ForkNode1" (inside E1)
E9. AddStructuralFeatureValueAction "Write(count)" (inside E1)
E10. InputPin "value" (inside E9)
E11. InputPin "target" (inside E9)
E12. ValueSpecificationAction "1" (inside E1)
E13. OutputPin "value" (inside E12)
E14. CallBehaviorAction (no label) (inside E1)
E15. InputPin "x" (inside E14)
E16. InputPin "y" (inside E14)
E17. OutputPin "result" (inside E14)
E18. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E19. CallOperationAction "Call(trace)" (inside E1)
E20. InputPin "segment" (inside E19)
E21. InputPin "target" (inside E19)
E22. ValueSpecificationAction "T3" (inside E1)
E23. OutputPin "value" (inside E22)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E8
R3. ObjectFlow from E8 to E6
R4. ObjectFlow from E8 to E11
R5. ObjectFlow from E7 to E15
R6. ObjectFlow from E13 to E16
R7. ObjectFlow from E17 to E10
R8. ControlFlow from E9 to E19
R9. ObjectFlow from E8 to E21
R10. ControlFlow from E19 to E18
R11. ObjectFlow from E23 to E20
