Draw the following UML diagram in UML XMI. It has 31 elements and 13 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "exit"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "this" (inside E3)
E5. CallOperationAction "Call(trace)" (inside E1)
E6. InputPin "segment" (inside E5)
E7. InputPin "target" (inside E5)
E8. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E9. CallBehaviorAction "call('concat')" (inside E1)
E10. InputPin "x" (inside E9)
E11. InputPin "y" (inside E9)
E12. OutputPin "result" (inside E9)
E13. ValueSpecificationAction "S1(exit)" (inside E1)
E14. OutputPin "value" (inside E13)
E15. CallBehaviorAction "call('concat')" (inside E1)
E16. InputPin "x" (inside E15)
E17. InputPin "y" (inside E15)
E18. OutputPin "result" (inside E15)
E19. CallBehaviorAction "call(format)" (inside E1)
E20. InputPin "input" (inside E19)
E21. InputPin "value" (inside E19)
E22. OutputPin (no label) (inside E19)
E23. CallBehaviorAction "call(format)" (inside E1)
E24. InputPin "input" (inside E23)
E25. InputPin "value" (inside E23)
E26. OutputPin (no label) (inside E23)
E27. ValueSpecificationAction "true" (inside E1)
E28. OutputPin "value" (inside E27)
E29. ForkNode "ForkNode1" (inside E1)
E30. ActivityParameterNode "p1" (inside E1)
E31. ActivityParameterNode "p2" (inside E1)

Relationships:
R1. ControlFlow from E2 to E3
R2. ControlFlow from E5 to E8
R3. ObjectFlow from E4 to E7
R4. ObjectFlow from E31 to E21
R5. ObjectFlow from E14 to E16
R6. ObjectFlow from E12 to E17
R7. ObjectFlow from E18 to E6
R8. ObjectFlow from E22 to E11
R9. ObjectFlow from E26 to E10
R10. ObjectFlow from E30 to E25
R11. ObjectFlow from E28 to E29
R12. ObjectFlow from E29 to E20
R13. ObjectFlow from E29 to E24
