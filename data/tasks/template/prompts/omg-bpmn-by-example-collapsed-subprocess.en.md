Draw the following BPMN diagram in BPMN 2.0 XML. It has 15 elements and 14 relationships.
Title: Collapsed SubProcess

Elements:
E1. task "Order Handling"
E2. endEvent with terminateEventDefinition (no label)
E3. task "Quotation Handling"
E4. subProcess "Approve Order"
E5. userTask "Review Order"
E6. exclusiveGateway (no label)
E7. parallelGateway (no label)
E8. parallelGateway (no label)
E9. endEvent (no label)
E10. startEvent (no label)
E11. userTask "Approve Customer" (inside E4)
E12. userTask "Approve Product" (inside E4)
E13. endEvent (no label) (inside E4)
E14. startEvent (no label) (inside E4)
E15. task "Shipping Handling"

Relationships:
R1. sequenceFlow from E14 to E11
R2. sequenceFlow from E11 to E12
R3. sequenceFlow from E12 to E13
R4. sequenceFlow from E10 to E3
R5. sequenceFlow from E3 to E4
R6. sequenceFlow from E4 to E6
R7. sequenceFlow from E6 to E7 "Approved"
R8. sequenceFlow from E7 to E1
R9. sequenceFlow from E7 to E15
R10. sequenceFlow from E1 to E8
R11. sequenceFlow from E15 to E8
R12. sequenceFlow from E8 to E5
R13. sequenceFlow from E5 to E9
R14. sequenceFlow from E6 to E2
