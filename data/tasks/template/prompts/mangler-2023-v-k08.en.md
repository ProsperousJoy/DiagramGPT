Draw the following BPMN diagram in BPMN 2.0 XML. It has 25 elements and 29 relationships.
Title: V_k08

Elements:
E1. manualTask "customer logs into E-Shop"
E2. serviceTask "customer credentials being checked by system"
E3. manualTask "customer selects a product"
E4. manualTask "customer adds product to shopping cart"
E5. manualTask "customer saves product"
E6. manualTask "customer checks if product was already selected"
E7. serviceTask "Payment is prepared by system"
E8. exclusiveGateway "succesful login?"
E9. exclusiveGateway (no label)
E10. exclusiveGateway "has customer selected all desired products?"
E11. parallelGateway (no label)
E12. startEvent "Open E-Shop Homepage"
E13. manualTask "customer enters payment data"
E14. task "customer waits until bank confirms payment"
E15. parallelGateway (no label)
E16. parallelGateway (no label)
E17. serviceTask "Shipment is prepared by system"
E18. manualTask "customer enters shipping address"
E19. serviceTask "order is being finished by system"
E20. exclusiveGateway "if shipping adress == billing adress?"
E21. exclusiveGateway (no label)
E22. parallelGateway (no label)
E23. exclusiveGateway (no label)
E24. endEvent "Close E-Shop Homepage"
E25. manualTask "customer enters an independent billing adress"

Relationships:
R1. sequenceFlow from E12 to E1
R2. sequenceFlow from E1 to E2
R3. sequenceFlow from E2 to E8
R4. sequenceFlow from E3 to E4
R5. sequenceFlow from E4 to E5
R6. sequenceFlow from E5 to E6
R7. sequenceFlow from E6 to E10
R8. sequenceFlow from E11 to E7
R9. sequenceFlow from E11 to E17
R10. sequenceFlow from E22 to E19
R11. sequenceFlow from E13 to E16
R12. sequenceFlow from E7 to E15
R13. sequenceFlow from E17 to E15
R14. sequenceFlow from E15 to E13
R15. sequenceFlow from E16 to E18
R16. sequenceFlow from E18 to E20
R17. sequenceFlow from E25 to E21
R18. sequenceFlow from E21 to E22
R19. sequenceFlow from E20 to E21 "Yes"
R20. sequenceFlow from E20 to E25 "No"
R21. sequenceFlow from E10 to E11 "Yes"
R22. sequenceFlow from E19 to E23
R23. sequenceFlow from E23 to E24
R24. sequenceFlow from E9 to E3
R25. sequenceFlow from E8 to E9 "Yes"
R26. sequenceFlow from E16 to E14
R27. sequenceFlow from E14 to E22
R28. sequenceFlow from E10 to E9 "No"
R29. sequenceFlow from E8 to E23 "No"
