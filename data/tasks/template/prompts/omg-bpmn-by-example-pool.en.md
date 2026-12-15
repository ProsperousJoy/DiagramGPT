Draw the following BPMN diagram in BPMN 2.0 XML. It has 12 elements and 11 relationships.
Title: Pool

Elements:
E1. participant "Buyer"
E2. task "Order Handling" (inside E1)
E3. endEvent with terminateEventDefinition (no label) (inside E1)
E4. task "Quotation Handling" (inside E1)
E5. userTask "Approve Order" (inside E1)
E6. userTask "Review Order" (inside E1)
E7. exclusiveGateway (no label) (inside E1)
E8. parallelGateway (no label) (inside E1)
E9. parallelGateway (no label) (inside E1)
E10. endEvent (no label) (inside E1)
E11. startEvent (no label) (inside E1)
E12. task "Shipping Handling" (inside E1)

Relationships:
R1. sequenceFlow from E11 to E4
R2. sequenceFlow from E4 to E5
R3. sequenceFlow from E5 to E7
R4. sequenceFlow from E7 to E8 "Approved"
R5. sequenceFlow from E8 to E2
R6. sequenceFlow from E8 to E12
R7. sequenceFlow from E2 to E9
R8. sequenceFlow from E12 to E9
R9. sequenceFlow from E9 to E6
R10. sequenceFlow from E6 to E10
R11. sequenceFlow from E7 to E3
