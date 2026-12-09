Draw the following BPMN diagram in BPMN 2.0 XML. It has 15 elements and 14 relationships.
Title: Expanded SubProcess

Elements:
E1. task "Order Handling"
E2. subProcess "Approver Order"
E3. endEvent with terminateEventDefinition (no label)
E4. task "Quotation Handling"
E5. userTask "Approve Customer" (inside E2)
E6. userTask "Approve Product" (inside E2)
E7. userTask "Review Order"
E8. exclusiveGateway (no label)
E9. parallelGateway (no label)
E10. parallelGateway (no label)
E11. endEvent (no label) (inside E2)
E12. endEvent (no label)
E13. startEvent (no label)
E14. startEvent (no label) (inside E2)
E15. task "Shipping Handling"

Relationships:
R1. sequenceFlow from E14 to E5
R2. sequenceFlow from E5 to E6
R3. sequenceFlow from E6 to E11
R4. sequenceFlow from E13 to E4
R5. sequenceFlow from E4 to E2
R6. sequenceFlow from E2 to E8
R7. sequenceFlow from E8 to E9 "Approved"
R8. sequenceFlow from E9 to E1
R9. sequenceFlow from E9 to E15
R10. sequenceFlow from E1 to E10
R11. sequenceFlow from E15 to E10
R12. sequenceFlow from E10 to E7
R13. sequenceFlow from E7 to E12
R14. sequenceFlow from E8 to E3
