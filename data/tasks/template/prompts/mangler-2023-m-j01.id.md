Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 34 elemen dan 47 hubungan.
Judul: M_j01

Elemen:
E1. participant "Customer"
E2. participant "Production Chainsaw GmbH"
E3. lane (tanpa label) (di dalam E2)
E4. dataObjectReference "Feedback" (di dalam E2)
E5. serviceTask "Order guide bar" (di dalam E3)
E6. sendTask "Send chainsaw to customer" (di dalam E3)
E7. receiveTask "Recieve feedback" (di dalam E3)
E8. receiveTask "Send update" (di dalam E3)
E9. serviceTask "Order chain" (di dalam E3)
E10. intermediateCatchEvent dengan timerEventDefinition "24 hours passed" (di dalam E3)
E11. sendTask "Send order to customer" (di dalam E3)
E12. sendTask "Request porperties" (di dalam E3)
E13. receiveTask "Recieve properties" (di dalam E3)
E14. manualTask "Set properties" (di dalam E3)
E15. serviceTask "Order motor" (di dalam E3)
E16. manualTask "Inspect parts" (di dalam E3)
E17. manualTask "Assemble parts" (di dalam E3)
E18. sendTask "Request number of chainsaws needed" (di dalam E3)
E19. receiveTask "Receive number of chainsaws needed" (di dalam E3)
E20. parallelGateway (tanpa label) (di dalam E3)
E21. parallelGateway (tanpa label) (di dalam E3)
E22. eventBasedGateway (tanpa label) (di dalam E3)
E23. exclusiveGateway "Parts assembled?" (di dalam E3)
E24. exclusiveGateway "Positive feedback available?" (di dalam E3)
E25. exclusiveGateway (tanpa label) (di dalam E3)
E26. exclusiveGateway "Customer likes chainsaw?" (di dalam E3)
E27. exclusiveGateway "Number of chainsaws needed produced?" (di dalam E3)
E28. exclusiveGateway (tanpa label) (di dalam E3)
E29. startEvent "Chainsaw order request" (di dalam E3)
E30. intermediateCatchEvent dengan messageEventDefinition "All parts recieved" (di dalam E3)
E31. endEvent "Chainsaw order completed" (di dalam E3)
E32. serviceTask "Order color" (di dalam E3)
E33. task "Set number" (di dalam E3)
E34. serviceTask "Order protective shield" (di dalam E3)

Hubungan:
R1. messageFlow dari E8 ke E1
R2. messageFlow dari E1 ke E13
R3. messageFlow dari E1 ke E7
R4. messageFlow dari E6 ke E1
R5. messageFlow dari E1 ke E19
R6. messageFlow dari E18 ke E1
R7. messageFlow dari E12 ke E1
R8. messageFlow dari E11 ke E1
R9. dataInputAssociation dari E4 ke E7
R10. sequenceFlow dari E29 ke E12
R11. sequenceFlow dari E13 ke E14
R12. sequenceFlow dari E14 ke E28
R13. sequenceFlow dari E20 ke E5
R14. sequenceFlow dari E20 ke E9
R15. sequenceFlow dari E20 ke E15
R16. sequenceFlow dari E20 ke E32
R17. sequenceFlow dari E20 ke E34
R18. sequenceFlow dari E5 ke E21
R19. sequenceFlow dari E9 ke E21
R20. sequenceFlow dari E15 ke E21
R21. sequenceFlow dari E32 ke E21
R22. sequenceFlow dari E34 ke E21
R23. sequenceFlow dari E16 ke E17
R24. sequenceFlow dari E10 ke E8
R25. sequenceFlow dari E22 ke E30
R26. sequenceFlow dari E17 ke E23
R27. sequenceFlow dari E22 ke E10
R28. sequenceFlow dari E8 ke E23
R29. sequenceFlow dari E21 ke E22
R30. sequenceFlow dari E6 ke E7
R31. sequenceFlow dari E7 ke E25
R32. sequenceFlow dari E25 ke E26
R33. sequenceFlow dari E18 ke E19
R34. sequenceFlow dari E28 ke E20
R35. sequenceFlow dari E33 ke E28
R36. sequenceFlow dari E19 ke E27
R37. sequenceFlow dari E11 ke E31
R38. sequenceFlow dari E12 ke E13
R39. sequenceFlow dari E30 ke E16
R40. sequenceFlow dari E23 ke E24 "yes"
R41. sequenceFlow dari E23 ke E22 "no"
R42. sequenceFlow dari E24 ke E25 "yes"
R43. sequenceFlow dari E24 ke E6 "no"
R44. sequenceFlow dari E26 ke E18 "yes"
R45. sequenceFlow dari E26 ke E12 "no"
R46. sequenceFlow dari E27 ke E33 "no"
R47. sequenceFlow dari E27 ke E11 "yes"
