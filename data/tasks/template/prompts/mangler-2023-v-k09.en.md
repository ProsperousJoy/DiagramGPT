Draw the following BPMN diagram in BPMN 2.0 XML. It has 20 elements and 23 relationships.
Title: V_k09

Elements:
E1. serviceTask "Read order"
E2. manualTask "Withdraw the Product from warehouse"
E3. serviceTask "Check if product is in stock"
E4. exclusiveGateway (no label)
E5. exclusiveGateway "Is in stock?"
E6. startEvent "Storage management"
E7. manualTask "Check if the whole order is ready for shipment"
E8. exclusiveGateway "Order is ready for shipment?"
E9. serviceTask "Reorder from wholesaler"
E10. parallelGateway (no label)
E11. manualTask "Register in stock management system"
E12. serviceTask "Waiting until arrives (handling system)"
E13. serviceTask "Demand delivery delay penalty from the wholesaler"
E14. exclusiveGateway (no label)
E15. manualTask "Courier is requested"
E16. manualTask "Packing the products"
E17. exclusiveGateway "Arrived after more than ten days?"
E18. parallelGateway (no label)
E19. manualTask "Shipping the order"
E20. endEvent "Order was shipped"

Relationships:
R1. sequenceFlow from E6 to E1
R2. sequenceFlow from E1 to E4
R3. sequenceFlow from E3 to E5
R4. sequenceFlow from E5 to E2 "Yes"
R5. sequenceFlow from E5 to E9 "No"
R6. sequenceFlow from E9 to E12
R7. sequenceFlow from E12 to E17
R8. sequenceFlow from E13 to E14
R9. sequenceFlow from E17 to E13 "Yes"
R10. sequenceFlow from E2 to E7
R11. sequenceFlow from E11 to E7
R12. sequenceFlow from E7 to E8
R13. sequenceFlow from E19 to E20
R14. sequenceFlow from E14 to E11
R15. sequenceFlow from E4 to E3
R16. sequenceFlow from E8 to E4 "No"
R17. sequenceFlow from E17 to E14 "No"
R18. sequenceFlow from E18 to E19
R19. sequenceFlow from E10 to E16
R20. sequenceFlow from E15 to E18
R21. sequenceFlow from E8 to E10 "Yes"
R22. sequenceFlow from E10 to E15
R23. sequenceFlow from E16 to E18
