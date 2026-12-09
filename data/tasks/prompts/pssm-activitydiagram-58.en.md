Draw the following UML diagram in UML XMI. It has 15 elements and 9 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Deferred004_Tester_B$behavior$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. AcceptEventAction "accept(Start)" (inside E1)
E4. ReadStructuralFeatureAction "read(testable)" (inside E1)
E5. InputPin "tester" (inside E4)
E6. OutputPin "target" (inside E4)
E7. ReadSelfAction "this" (inside E1)
E8. OutputPin "tester" (inside E7)
E9. ForkNode "ForkNode1" (inside E1)
E10. SendSignalAction "Send(AnotherSignal)" (inside E1)
E11. InputPin "target" (inside E10)
E12. SendSignalAction "Send(Continue)" (inside E1)
E13. InputPin "target" (inside E12)
E14. SendSignalAction "Send(Pending)" (inside E1)
E15. InputPin "target" (inside E14)

Relationships:
R1. ControlFlow from E2 to E3
R2. ControlFlow from E3 to E7
R3. ObjectFlow from E8 to E5
R4. ObjectFlow from E6 to E9
R5. ObjectFlow from E9 to E11
R6. ObjectFlow from E9 to E13
R7. ControlFlow from E10 to E12
R8. ObjectFlow from E9 to E15
R9. ControlFlow from E12 to E14
