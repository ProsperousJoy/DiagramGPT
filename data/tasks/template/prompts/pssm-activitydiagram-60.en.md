Draw the following UML diagram in UML XMI. It has 18 elements and 10 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Event019_Tester_A$behavior$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. AcceptEventAction "wait(Start)" (inside E1)
E4. ReadSelfAction "this" (inside E1)
E5. OutputPin "tester" (inside E4)
E6. ReadStructuralFeatureAction "read(testable)" (inside E1)
E7. InputPin "o" (inside E6)
E8. OutputPin "target" (inside E6)
E9. CallOperationAction "call(op)" (inside E1)
E10. InputPin "target" (inside E9)
E11. ForkNode "ForkNode1" (inside E1)
E12. CallOperationAction "call('trace')" (inside E1)
E13. InputPin "segment" (inside E12)
E14. InputPin "target" (inside E12)
E15. ValueSpecificationAction "End" (inside E1)
E16. OutputPin (no label) (inside E15)
E17. SendSignalAction "send(Continue)" (inside E1)
E18. InputPin "target" (inside E17)

Relationships:
R1. ControlFlow from E2 to E3
R2. ControlFlow from E3 to E4
R3. ObjectFlow from E5 to E7
R4. ObjectFlow from E8 to E11
R5. ObjectFlow from E11 to E10
R6. ObjectFlow from E11 to E14
R7. ControlFlow from E9 to E12
R8. ObjectFlow from E16 to E13
R9. ControlFlow from E12 to E17
R10. ObjectFlow from E11 to E18
