Draw the following UML diagram in UML XMI. It has 13 elements and 7 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "Standalone001_Tester$behavior$1"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "tester" (inside E3)
E5. AcceptEventAction "wait(Start)" (inside E1)
E6. ReadStructuralFeatureAction "read(testabel)" (inside E1)
E7. InputPin "tester" (inside E6)
E8. OutputPin "target" (inside E6)
E9. ForkNode "ForkNode1" (inside E1)
E10. SendSignalAction "Send(Continue)" (inside E1)
E11. InputPin "test" (inside E10)
E12. SendSignalAction "Send(Continue)" (inside E1)
E13. InputPin "test" (inside E12)

Relationships:
R1. ControlFlow from E2 to E5
R2. ControlFlow from E5 to E3
R3. ObjectFlow from E4 to E7
R4. ObjectFlow from E8 to E9
R5. ControlFlow from E10 to E12
R6. ObjectFlow from E9 to E11
R7. ObjectFlow from E9 to E13
