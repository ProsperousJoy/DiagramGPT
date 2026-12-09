Draw the following UML diagram in UML XMI. It has 13 elements and 7 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Behavior004_Tester$behavior$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "this" (inside E3)
E5. ReadStructuralFeatureAction "read(testable)" (inside E1)
E6. InputPin "tester" (inside E5)
E7. OutputPin "target" (inside E5)
E8. SendSignalAction "Send(AnotherSignal)" (inside E1)
E9. InputPin "target" (inside E8)
E10. AcceptEventAction "accept(Start)" (inside E1)
E11. ForkNode "ForkNode1" (inside E1)
E12. SendSignalAction "Send(Continue)" (inside E1)
E13. InputPin "target" (inside E12)

Relationships:
R1. ControlFlow from E2 to E10
R2. ObjectFlow from E4 to E6
R3. ObjectFlow from E7 to E11
R4. ControlFlow from E10 to E3
R5. ObjectFlow from E11 to E9
R6. ObjectFlow from E11 to E13
R7. ControlFlow from E8 to E12
