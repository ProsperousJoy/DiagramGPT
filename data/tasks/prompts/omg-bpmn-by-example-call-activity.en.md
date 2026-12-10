Draw the following BPMN diagram in BPMN 2.0 XML. It has 15 elements and 14 relationships.
Title: Call Activity

Elements:
E1. task "Order Handling"
E2. endEvent with terminateEventDefinition (no label)
E3. userTask "Approve Customer"
E4. userTask "Approve Product"
E5. task "Quotation Handling"
E6. callActivity "Approve Order"
E7. userTask "Review Order"
E8. exclusiveGateway (no label)
E9. parallelGateway (no label)
E10. parallelGateway (no label)
E11. endEvent (no label)
E12. startEvent (no label)
E13. endEvent (no label)
E14. startEvent (no label)
E15. task "Shipping Handling"

Relationships:
R1. sequenceFlow from E14 to E5
R2. sequenceFlow from E5 to E6
R3. sequenceFlow from E6 to E8
R4. sequenceFlow from E8 to E9 "Approved"
R5. sequenceFlow from E9 to E1
R6. sequenceFlow from E9 to E15
R7. sequenceFlow from E1 to E10
R8. sequenceFlow from E15 to E10
R9. sequenceFlow from E10 to E7
R10. sequenceFlow from E7 to E13
R11. sequenceFlow from E8 to E2
R12. sequenceFlow from E12 to E3
R13. sequenceFlow from E3 to E4
R14. sequenceFlow from E4 to E11
