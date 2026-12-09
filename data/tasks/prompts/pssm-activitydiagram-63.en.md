Draw the following UML diagram in UML XMI. It has 22 elements and 10 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Event019_Tester_C$behavior$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. AcceptEventAction "accept(Start)" (inside E1)
E4. ReadSelfAction "this" (inside E1)
E5. OutputPin "this" (inside E4)
E6. ReadStructuralFeatureAction "read(testable)" (inside E1)
E7. InputPin "tester" (inside E6)
E8. OutputPin "target" (inside E6)
E9. CallOperationAction "call(op1)" (inside E1)
E10. InputPin "p1" (inside E9)
E11. InputPin "p2" (inside E9)
E12. InputPin "target" (inside E9)
E13. ValueSpecificationAction "input" (inside E1)
E14. OutputPin "value" (inside E13)
E15. ValueSpecificationAction "42" (inside E1)
E16. OutputPin "value" (inside E15)
E17. ForkNode "ForkNode1" (inside E1)
E18. CallOperationAction "Call(op2)" (inside E1)
E19. InputPin "p1" (inside E18)
E20. InputPin "target" (inside E18)
E21. ValueSpecificationAction "true" (inside E1)
E22. OutputPin "value" (inside E21)

Relationships:
R1. ControlFlow from E2 to E3
R2. ControlFlow from E3 to E4
R3. ObjectFlow from E5 to E7
R4. ObjectFlow from E8 to E17
R5. ObjectFlow from E16 to E10
R6. ObjectFlow from E14 to E11
R7. ObjectFlow from E17 to E12
R8. ObjectFlow from E17 to E20
R9. ObjectFlow from E22 to E19
R10. ControlFlow from E9 to E18
