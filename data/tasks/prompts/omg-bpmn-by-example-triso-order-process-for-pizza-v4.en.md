Draw the following BPMN diagram in BPMN 2.0 XML. It has 23 elements and 24 relationships.
Title: triso - Order Process for Pizza V4

Elements:
E1. participant "Pizza Customer"
E2. task "Select a pizza" (inside E1)
E3. task "Order a pizza" (inside E1)
E4. task "Pay the pizza" (inside E1)
E5. task "Eat the pizza" (inside E1)
E6. eventBasedGateway (no label) (inside E1)
E7. intermediateCatchEvent with messageEventDefinition "pizza received" (inside E1)
E8. endEvent "Hunger satisfied" (inside E1)
E9. startEvent "Hungry for pizza" (inside E1)
E10. task "Ask for the pizza" (inside E1)
E11. intermediateCatchEvent with timerEventDefinition "60 minutes" (inside E1)
E12. participant "Pizza vendor"
E13. lane "clerk" (inside E12)
E14. task "Calm customer" (inside E13)
E15. parallelGateway (no label) (inside E13)
E16. intermediateCatchEvent with messageEventDefinition "„where is my pizza?“" (inside E13)
E17. startEvent with messageEventDefinition "Order received" (inside E13)
E18. lane "pizza chef" (inside E12)
E19. task "Bake the pizza" (inside E18)
E20. lane "delivery boy" (inside E12)
E21. task "Deliver the pizza" (inside E20)
E22. task "Receive payment" (inside E20)
E23. endEvent with terminateEventDefinition (no label) (inside E20)

Relationships:
R1. sequenceFlow from E17 to E15
R2. sequenceFlow from E19 to E21
R3. sequenceFlow from E21 to E22
R4. sequenceFlow from E22 to E23
R5. sequenceFlow from E15 to E16
R6. sequenceFlow from E15 to E19
R7. sequenceFlow from E14 to E16
R8. sequenceFlow from E16 to E14
R9. sequenceFlow from E9 to E2
R10. sequenceFlow from E2 to E3
R11. sequenceFlow from E3 to E6
R12. sequenceFlow from E6 to E7
R13. sequenceFlow from E6 to E11
R14. sequenceFlow from E11 to E10
R15. sequenceFlow from E7 to E4
R16. sequenceFlow from E10 to E6
R17. sequenceFlow from E4 to E5
R18. sequenceFlow from E5 to E8
R19. messageFlow from E3 to E17 "pizza order"
R20. messageFlow from E10 to E16
R21. messageFlow from E22 to E4 "receipt"
R22. messageFlow from E4 to E22 "money"
R23. messageFlow from E21 to E7 "pizza"
R24. messageFlow from E14 to E10
