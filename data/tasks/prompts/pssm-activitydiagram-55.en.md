Draw the following UML diagram in UML XMI. It has 15 elements and 9 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Deferred004_Tester_A$behavior$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. AcceptEventAction "Accept(Start)" (inside E1)
E4. ReadSelfAction "this" (inside E1)
E5. OutputPin "tester" (inside E4)
E6. ReadStructuralFeatureAction "read(testable)" (inside E1)
E7. InputPin "tester" (inside E6)
E8. OutputPin "target" (inside E6)
E9. ForkNode "ForkNode1" (inside E1)
E10. SendSignalAction "Send(Continue)" (inside E1)
E11. InputPin (no label) (inside E10)
E12. SendSignalAction "Send(Pending)" (inside E1)
E13. InputPin (no label) (inside E12)
E14. SendSignalAction "Send(AnotherSignal)" (inside E1)
E15. InputPin (no label) (inside E14)

Relationships:
R1. ControlFlow from E2 to E3
R2. ControlFlow from E3 to E4
R3. ObjectFlow from E5 to E7
R4. ObjectFlow from E8 to E9
R5. ObjectFlow from E9 to E11
R6. ObjectFlow from E9 to E13
R7. ObjectFlow from E9 to E15
R8. ControlFlow from E10 to E12
R9. ControlFlow from E12 to E14
