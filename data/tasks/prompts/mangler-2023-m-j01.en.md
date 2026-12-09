Draw the following BPMN diagram in BPMN 2.0 XML. It has 34 elements and 47 relationships.
Title: M_j01

Elements:
E1. participant "Customer"
E2. participant "Production Chainsaw GmbH"
E3. lane (no label) (inside E2)
E4. dataObjectReference "Feedback" (inside E2)
E5. serviceTask "Order guide bar" (inside E3)
E6. sendTask "Send chainsaw to customer" (inside E3)
E7. receiveTask "Recieve feedback" (inside E3)
E8. receiveTask "Send update" (inside E3)
E9. serviceTask "Order chain" (inside E3)
E10. intermediateCatchEvent with timerEventDefinition "24 hours passed" (inside E3)
E11. sendTask "Send order to customer" (inside E3)
E12. sendTask "Request porperties" (inside E3)
E13. receiveTask "Recieve properties" (inside E3)
E14. manualTask "Set properties" (inside E3)
E15. serviceTask "Order motor" (inside E3)
E16. manualTask "Inspect parts" (inside E3)
E17. manualTask "Assemble parts" (inside E3)
E18. sendTask "Request number of chainsaws needed" (inside E3)
E19. receiveTask "Receive number of chainsaws needed" (inside E3)
E20. parallelGateway (no label) (inside E3)
E21. parallelGateway (no label) (inside E3)
E22. eventBasedGateway (no label) (inside E3)
E23. exclusiveGateway "Parts assembled?" (inside E3)
E24. exclusiveGateway "Positive feedback available?" (inside E3)
E25. exclusiveGateway (no label) (inside E3)
E26. exclusiveGateway "Customer likes chainsaw?" (inside E3)
E27. exclusiveGateway "Number of chainsaws needed produced?" (inside E3)
E28. exclusiveGateway (no label) (inside E3)
E29. startEvent "Chainsaw order request" (inside E3)
E30. intermediateCatchEvent with messageEventDefinition "All parts recieved" (inside E3)
E31. endEvent "Chainsaw order completed" (inside E3)
E32. serviceTask "Order color" (inside E3)
E33. task "Set number" (inside E3)
E34. serviceTask "Order protective shield" (inside E3)

Relationships:
R1. messageFlow from E8 to E1
R2. messageFlow from E1 to E13
R3. messageFlow from E1 to E7
R4. messageFlow from E6 to E1
R5. messageFlow from E1 to E19
R6. messageFlow from E18 to E1
R7. messageFlow from E12 to E1
R8. messageFlow from E11 to E1
R9. dataInputAssociation from E4 to E7
R10. sequenceFlow from E29 to E12
R11. sequenceFlow from E13 to E14
R12. sequenceFlow from E14 to E28
R13. sequenceFlow from E20 to E5
R14. sequenceFlow from E20 to E9
R15. sequenceFlow from E20 to E15
R16. sequenceFlow from E20 to E32
R17. sequenceFlow from E20 to E34
R18. sequenceFlow from E5 to E21
R19. sequenceFlow from E9 to E21
R20. sequenceFlow from E15 to E21
R21. sequenceFlow from E32 to E21
R22. sequenceFlow from E34 to E21
R23. sequenceFlow from E16 to E17
R24. sequenceFlow from E10 to E8
R25. sequenceFlow from E22 to E30
R26. sequenceFlow from E17 to E23
R27. sequenceFlow from E22 to E10
R28. sequenceFlow from E8 to E23
R29. sequenceFlow from E21 to E22
R30. sequenceFlow from E6 to E7
R31. sequenceFlow from E7 to E25
R32. sequenceFlow from E25 to E26
R33. sequenceFlow from E18 to E19
R34. sequenceFlow from E28 to E20
R35. sequenceFlow from E33 to E28
R36. sequenceFlow from E19 to E27
R37. sequenceFlow from E11 to E31
R38. sequenceFlow from E12 to E13
R39. sequenceFlow from E30 to E16
R40. sequenceFlow from E23 to E24 "yes"
R41. sequenceFlow from E23 to E22 "no"
R42. sequenceFlow from E24 to E25 "yes"
R43. sequenceFlow from E24 to E6 "no"
R44. sequenceFlow from E26 to E18 "yes"
R45. sequenceFlow from E26 to E12 "no"
R46. sequenceFlow from E27 to E33 "no"
R47. sequenceFlow from E27 to E11 "yes"
