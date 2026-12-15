Draw the following BPMN diagram in BPMN 2.0 XML. It has 23 elements and 26 relationships.
Title: V_g01

Elements:
E1. serviceTask "The Robot makes the fries"
E2. serviceTask "The Robot asks fries or wedges."
E3. exclusiveGateway "fries?"
E4. exclusiveGateway (no label)
E5. serviceTask "The Robot makes the wedges"
E6. parallelGateway (no label)
E7. parallelGateway (no label)
E8. userTask "The customer tells drink size"
E9. serviceTask "The Robots starts to make the drink"
E10. userTask "The customer goes to the Robot"
E11. serviceTask "The Robot asks an order"
E12. serviceTask "The Robot prepares the burger"
E13. serviceTask "The Robot gives an order status"
E14. userTask "The customer pays an order"
E15. serviceTask "An order delievered via conveyor belt"
E16. userTask "The customer receives an order"
E17. manualTask "The customer leaves the building"
E18. exclusiveGateway "Menu?"
E19. exclusiveGateway (no label)
E20. exclusiveGateway (no label)
E21. exclusiveGateway "order finished?"
E22. startEvent "Start"
E23. endEvent "End"

Relationships:
R1. sequenceFlow from E22 to E10
R2. sequenceFlow from E10 to E11
R3. sequenceFlow from E11 to E18
R4. sequenceFlow from E2 to E3
R5. sequenceFlow from E3 to E5 "no"
R6. sequenceFlow from E1 to E4
R7. sequenceFlow from E5 to E4
R8. sequenceFlow from E4 to E7
R9. sequenceFlow from E9 to E7
R10. sequenceFlow from E7 to E19
R11. sequenceFlow from E18 to E6
R12. sequenceFlow from E6 to E2
R13. sequenceFlow from E3 to E1
R14. sequenceFlow from E15 to E16
R15. sequenceFlow from E16 to E17
R16. sequenceFlow from E17 to E23
R17. sequenceFlow from E13 to E21
R18. sequenceFlow from E14 to E15
R19. sequenceFlow from E21 to E14
R20. sequenceFlow from E19 to E20
R21. sequenceFlow from E20 to E12
R22. sequenceFlow from E21 to E20
R23. sequenceFlow from E12 to E13
R24. sequenceFlow from E18 to E19
R25. sequenceFlow from E6 to E8
R26. sequenceFlow from E8 to E9
