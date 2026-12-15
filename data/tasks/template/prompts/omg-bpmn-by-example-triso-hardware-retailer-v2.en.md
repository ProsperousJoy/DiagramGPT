Draw the following BPMN diagram in BPMN 2.0 XML. It has 21 elements and 19 relationships.
Title: triso - Hardware Retailer v2

Elements:
E1. participant "Hardware Retailer"
E2. lane "Logistics Manager" (inside E1)
E3. task "Take out extra insurance" (inside E2)
E4. lane "Clerk" (inside E1)
E5. task "Check if extra insurance is necessary" (inside E4)
E6. task "Fill in a Post label" (inside E4)
E7. inclusiveGateway (no label) (inside E4)
E8. inclusiveGateway (no label) (inside E4)
E9. task "Decide if normal post or special shipment" (inside E4)
E10. task "Request quotes from carriers" (inside E4)
E11. task "Assign a carrier & prepare paperwork" (inside E4)
E12. parallelGateway (no label) (inside E4)
E13. exclusiveGateway "Mode of delivery" (inside E4)
E14. exclusiveGateway (no label) (inside E4)
E15. startEvent "Goods to ship" (inside E4)
E16. lane "Warehouse Worker" (inside E1)
E17. task "Package goods" (inside E16)
E18. task "Add paperwork and move package to pick area" (inside E16)
E19. parallelGateway (no label) (inside E16)
E20. endEvent "Goods available for pick" (inside E16)
E21. textAnnotation "Insurance is included in carrier service" (inside E1)

Relationships:
R1. sequenceFlow from E15 to E12
R2. sequenceFlow from E12 to E9
R3. sequenceFlow from E9 to E13
R4. sequenceFlow from E13 to E10 "Special Carrier"
R5. sequenceFlow from E13 to E5 "Normal Post"
R6. sequenceFlow from E5 to E7
R7. sequenceFlow from E7 to E3 "extra insurance required"
R8. sequenceFlow from E7 to E6 "Always"
R9. sequenceFlow from E6 to E8
R10. sequenceFlow from E3 to E8
R11. sequenceFlow from E8 to E14
R12. sequenceFlow from E10 to E11
R13. sequenceFlow from E11 to E14
R14. sequenceFlow from E14 to E19
R15. sequenceFlow from E17 to E19
R16. sequenceFlow from E19 to E18
R17. sequenceFlow from E18 to E20
R18. sequenceFlow from E12 to E17
R19. association from R4 to E21
