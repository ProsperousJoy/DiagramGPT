Draw the following BPMN diagram in BPMN 2.0 XML. It has 19 elements and 17 relationships.
Title: 01-Dispatch-of-goods-en

Elements:
E1. participant "Dispatch of goods Computer Hardware Shop"
E2. lane "Logistics" (inside E1)
E3. task "Insure parcel" (inside E2)
E4. lane "Secretary" (inside E1)
E5. task "Write package label" (inside E4)
E6. inclusiveGateway (no label) (inside E4)
E7. inclusiveGateway (no label) (inside E4)
E8. task "Clarify shipment method" (inside E4)
E9. task "Get 3 offers from logistic companies" (inside E4)
E10. task "Select logistic company and place order" (inside E4)
E11. parallelGateway (no label) (inside E4)
E12. exclusiveGateway "Special sandling?" (inside E4)
E13. exclusiveGateway (no label) (inside E4)
E14. startEvent "Ship goods" (inside E4)
E15. lane "Warehouse" (inside E1)
E16. task "Package goods" (inside E15)
E17. task "Prepare for picking up goods" (inside E15)
E18. exclusiveGateway (no label) (inside E15)
E19. endEvent "Shipment prepared" (inside E15)

Relationships:
R1. sequenceFlow from E12 to E6 "no"
R2. sequenceFlow from E6 to E3 "If insurance necessary"
R3. sequenceFlow from E6 to E5 "always"
R4. sequenceFlow from E5 to E7
R5. sequenceFlow from E3 to E7
R6. sequenceFlow from E14 to E11
R7. sequenceFlow from E11 to E8
R8. sequenceFlow from E8 to E12
R9. sequenceFlow from E12 to E9 "yes"
R10. sequenceFlow from E9 to E10
R11. sequenceFlow from E10 to E13
R12. sequenceFlow from E7 to E13
R13. sequenceFlow from E13 to E18
R14. sequenceFlow from E16 to E18
R15. sequenceFlow from E18 to E17
R16. sequenceFlow from E17 to E19
R17. sequenceFlow from E11 to E16
