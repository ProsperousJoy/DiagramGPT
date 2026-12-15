Draw the following UML diagram in UML XMI. It has 13 elements and 7 relationships.
Title: ActivityDiagram

Elements:
E1. Activity "exit"
E2. InitialNode "InitialNode1" (inside E1)
E3. ReadSelfAction "this" (inside E1)
E4. OutputPin "this" (inside E3)
E5. CallOperationAction "Call(trace)" (inside E1)
E6. InputPin "segment" (inside E5)
E7. InputPin "target" (inside E5)
E8. ValueSpecificationAction "S1(exit)" (inside E1)
E9. OutputPin "value" (inside E8)
E10. ActivityFinalNode "ActivityFinalNode1" (inside E1)
E11. ForkNode "ForkNode1" (inside E1)
E12. SendSignalAction "Send(AnotherSignal)" (inside E1)
E13. InputPin "target" (inside E12)

Relationships:
R1. ControlFlow from E2 to E3
R2. ObjectFlow from E4 to E11
R3. ObjectFlow from E9 to E6
R4. ObjectFlow from E11 to E7
R5. ControlFlow from E5 to E12
R6. ControlFlow from E12 to E10
R7. ObjectFlow from E11 to E13
