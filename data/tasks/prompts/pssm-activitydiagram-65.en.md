Draw the following UML diagram in UML XMI. It has 23 elements and 9 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "effect"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "this" (inside E3)
E5. CallOperationAction "Call(trace)" (inside E1)
E6. InputPin "segment" (inside E5)
E7. InputPin "target" (inside E5)
E8. ValueSpecificationAction "S1(entry)" (inside E1)
E9. OutputPin "value" (inside E8)
E10. ValueSpecificationAction "output" (inside E1)
E11. OutputPin "value" (inside E10)
E12. CallBehaviorAction "call(concat)" (inside E1)
E13. InputPin "x" (inside E12)
E14. InputPin "y" (inside E12)
E15. OutputPin "result" (inside E12)
E16. ForkNode "ForkNode1" (inside E1)
E17. CallBehaviorAction "format" (inside E1)
E18. InputPin "input" (inside E17)
E19. InputPin "value" (inside E17)
E20. OutputPin (no label) (inside E17)
E21. ValueSpecificationAction "false" (inside E1)
E22. OutputPin "value" (inside E21)
E23. ActivityParameterNode "return" (inside E1)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E7
R3. ObjectFlow from E9 to E13
R4. ObjectFlow from E15 to E6
R5. ObjectFlow from E11 to E16
R6. ObjectFlow from E16 to E19
R7. ObjectFlow from E16 to E23
R8. ObjectFlow from E20 to E14
R9. ObjectFlow from E22 to E18
