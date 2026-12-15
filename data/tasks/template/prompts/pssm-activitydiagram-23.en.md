Draw the following UML diagram in UML XMI. It has 11 elements and 5 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "TrasnsitionExecutionAlgorithm_Tester$behavior$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. AcceptEventAction "Wait(Start)" (inside E1)
E4. SendSignalAction "Send(Continue)" (inside E1)
E5. InputPin "test" (inside E4)
E6. ReadSelfAction "this" (inside E1)
E7. OutputPin "this" (inside E6)
E8. ReadStructuralFeatureAction "Read(testable)" (inside E1)
E9. InputPin "target" (inside E8)
E10. OutputPin "value" (inside E8)
E11. ActivityFinalNode "ActivityFinalNode1" (inside E1)

Relationships:
R1. ControlFlow from E2 to E3
R2. ControlFlow from E3 to E6
R3. ObjectFlow from E10 to E5
R4. ObjectFlow from E7 to E9
R5. ControlFlow from E4 to E11
