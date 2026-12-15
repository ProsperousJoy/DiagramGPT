Draw the following BPMN diagram in BPMN 2.0 XML. It has 33 elements and 37 relationships.
Title: R_j04

Elements:
E1. intermediateCatchEvent with timerEventDefinition (no label)
E2. textAnnotation "check again after an appropriate period of time so that the car owner doesnt constantly get notifications/fines"
E3. textAnnotation "> 30 days"
E4. serviceTask "send fine to car owner"
E5. serviceTask "check how much time passed since car service was due"
E6. exclusiveGateway (no label)
E7. exclusiveGateway (no label)
E8. serviceTask "send reminder to car owner"
E9. serviceTask "notify car owner"
E10. textAnnotation "car not at facility"
E11. textAnnotation "< 30 days"
E12. serviceTask "check if car is registered"
E13. serviceTask "check if car was transferred to service facility"
E14. manualTask "repair car"
E15. serviceTask "pay via app"
E16. exclusiveGateway (no label)
E17. exclusiveGateway (no label)
E18. exclusiveGateway (no label)
E19. startEvent with timerEventDefinition (no label)
E20. manualTask "enter car problems at service facility"
E21. manualTask "select payment method"
E22. manualTask "confirm receipt of payment"
E23. manualTask "confirm successful repair and grant "Pickerl""
E24. manualTask "enter time for next service"
E25. textAnnotation "car is not registered"
E26. parallelGateway (no label)
E27. parallelGateway (no label)
E28. exclusiveGateway (no label)
E29. exclusiveGateway (no label)
E30. endEvent (no label)
E31. serviceTask "send status updates to car owner via e-mail"
E32. manualTask "use other payment method"
E33. textAnnotation "car is at facility"

Relationships:
R1. sequenceFlow from E12 to E16
R2. sequenceFlow from E16 to E9
R3. sequenceFlow from E9 to E17
R4. sequenceFlow from E21 to E28
R5. sequenceFlow from E28 to E32
R6. sequenceFlow from E28 to E15
R7. sequenceFlow from E32 to E29
R8. sequenceFlow from E15 to E29
R9. sequenceFlow from E29 to E22
R10. sequenceFlow from E22 to E23
R11. sequenceFlow from E13 to E18
R12. sequenceFlow from E23 to E24
R13. sequenceFlow from E20 to E26
R14. sequenceFlow from E26 to E14
R15. sequenceFlow from E26 to E31
R16. sequenceFlow from E31 to E27
R17. sequenceFlow from E14 to E27
R18. sequenceFlow from E24 to E30
R19. sequenceFlow from E27 to E21
R20. sequenceFlow from E17 to E13
R21. sequenceFlow from E4 to E7
R22. sequenceFlow from E8 to E7
R23. sequenceFlow from E5 to E6
R24. sequenceFlow from E6 to E8
R25. sequenceFlow from E6 to E4
R26. sequenceFlow from E7 to E1
R27. sequenceFlow from E18 to E5
R28. sequenceFlow from E18 to E20
R29. sequenceFlow from E19 to E12
R30. sequenceFlow from E1 to E13
R31. sequenceFlow from E16 to E17
R32. association from R24 to E11
R33. association from R25 to E3
R34. association from R27 to E10
R35. association from R28 to E33
R36. association from E2 to E1
R37. association from R31 to E25
