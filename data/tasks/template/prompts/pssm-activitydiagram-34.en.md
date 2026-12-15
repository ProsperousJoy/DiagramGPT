Draw the following UML diagram in UML XMI. It has 14 elements and 8 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Event016_Tester_A$behavior$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadStructuralFeatureAction "read(testable)" (inside E1)
E4. InputPin "target" (inside E3)
E5. OutputPin "testable" (inside E3)
E6. AcceptEventAction "wait(start)" (inside E1)
E7. ReadSelfAction "this" (inside E1)
E8. OutputPin "this" (inside E7)
E9. ForkNode "ForkNode1" (inside E1)
E10. SendSignalAction "Send(Continue)" (inside E1)
E11. InputPin "target" (inside E10)
E12. SendSignalAction "Send(Continue)" (inside E1)
E13. InputPin "target" (inside E12)
E14. ActivityFinalNode "ActivityFinalNode1" (inside E1)

Relationships:
R1. ControlFlow from E2 to E6
R2. ControlFlow from E6 to E7
R3. ObjectFlow from E8 to E4
R4. ObjectFlow from E5 to E9
R5. ObjectFlow from E9 to E11
R6. ObjectFlow from E9 to E13
R7. ControlFlow from E10 to E12
R8. ControlFlow from E12 to E14
