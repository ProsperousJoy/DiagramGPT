Draw the following UML diagram in UML XMI. It has 15 elements and 9 relationships.
Title: Tester_Transition_007$behavior$1

Elements:
E1. Activity "Transition007_Tester$behavior$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadStructuralFeatureAction "read(testable)" (inside E1)
E4. InputPin "this" (inside E3)
E5. OutputPin "target" (inside E3)
E6. ReadSelfAction "this" (inside E1)
E7. OutputPin "this" (inside E6)
E8. ForkNode "ForkNode1" (inside E1)
E9. SendSignalAction "Send(AnotherSignal)" (inside E1)
E10. InputPin "target" (inside E9)
E11. SendSignalAction "Send(Continue)" (inside E1)
E12. InputPin "target" (inside E11)
E13. SendSignalAction "Send(Continue)" (inside E1)
E14. InputPin "target" (inside E13)
E15. AcceptEventAction "Wait(Start)" (inside E1)

Relationships:
R1. ControlFlow from E2 to E15
R2. ObjectFlow from E7 to E4
R3. ObjectFlow from E5 to E8
R4. ObjectFlow from E8 to E10
R5. ControlFlow from E9 to E11
R6. ControlFlow from E11 to E13
R7. ObjectFlow from E8 to E12
R8. ObjectFlow from E8 to E14
R9. ControlFlow from E15 to E6
