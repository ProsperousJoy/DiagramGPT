Draw the following BPMN diagram in BPMN 2.0 XML. It has 11 elements and 11 relationships.
Title: Process

Elements:
E1. task "Order Handling"
E2. endEvent with terminateEventDefinition (no label)
E3. task "Quotation Handling"
E4. userTask "Approve Order"
E5. userTask "Review Order"
E6. exclusiveGateway (no label)
E7. parallelGateway (no label)
E8. parallelGateway (no label)
E9. endEvent (no label)
E10. startEvent (no label)
E11. task "Shipping Handling"

Relationships:
R1. sequenceFlow from E10 to E3
R2. sequenceFlow from E3 to E4
R3. sequenceFlow from E4 to E6
R4. sequenceFlow from E6 to E7 "Approved"
R5. sequenceFlow from E7 to E1
R6. sequenceFlow from E7 to E11
R7. sequenceFlow from E1 to E8
R8. sequenceFlow from E11 to E8
R9. sequenceFlow from E8 to E5
R10. sequenceFlow from E5 to E9
R11. sequenceFlow from E6 to E2
