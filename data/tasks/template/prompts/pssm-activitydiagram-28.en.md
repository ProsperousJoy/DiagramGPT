Draw the following UML diagram in UML XMI. It has 10 elements and 4 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Event002_Tester$behavior$1"
E2. AcceptEventAction "Wait(Start)" (inside E1)
E3. InitialNode "InitialNode1" (inside E1)
E4. ReadSelfAction "this" (inside E1)
E5. OutputPin "this" (inside E4)
E6. ReadStructuralFeatureAction "read(testable)" (inside E1)
E7. InputPin "target" (inside E6)
E8. OutputPin "testable" (inside E6)
E9. SendSignalAction "Send(Continue)" (inside E1)
E10. InputPin "target" (inside E9)

Relationships:
R1. ControlFlow from E3 to E2
R2. ControlFlow from E2 to E4
R3. ObjectFlow from E5 to E7
R4. ObjectFlow from E8 to E10
