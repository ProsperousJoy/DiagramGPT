Draw the following UML diagram in UML XMI. It has 23 elements and 12 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Event019_Tester_D$behavior$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. AcceptEventAction "accept(Start)" (inside E1)
E4. ReadSelfAction "this" (inside E1)
E5. OutputPin "this" (inside E4)
E6. ReadStructuralFeatureAction "read(testable)" (inside E1)
E7. InputPin "tester" (inside E6)
E8. OutputPin "target" (inside E6)
E9. ForkNode "ForkNode1" (inside E1)
E10. CallOperationAction "call(trace)" (inside E1)
E11. InputPin "segment" (inside E10)
E12. InputPin "target" (inside E10)
E13. CallOperationAction "call(op)" (inside E1)
E14. InputPin "target" (inside E13)
E15. OutputPin "output" (inside E13)
E16. SendSignalAction "Send(Continue)" (inside E1)
E17. InputPin "target" (inside E16)
E18. CallBehaviorAction "format" (inside E1)
E19. InputPin "input" (inside E18)
E20. InputPin "value" (inside E18)
E21. OutputPin (no label) (inside E18)
E22. ValueSpecificationAction "false" (inside E1)
E23. OutputPin "value" (inside E22)

Relationships:
R1. ControlFlow from E2 to E3
R2. ControlFlow from E3 to E4
R3. ObjectFlow from E5 to E7
R4. ObjectFlow from E8 to E9
R5. ObjectFlow from E9 to E12
R6. ObjectFlow from E9 to E14
R7. ObjectFlow from E15 to E20
R8. ControlFlow from E13 to E16
R9. ObjectFlow from E9 to E17
R10. ControlFlow from E10 to E16
R11. ObjectFlow from E23 to E19
R12. ObjectFlow from E21 to E11
