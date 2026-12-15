Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 33 elemen dan 37 hubungan.
Judul: R_j04

Elemen:
E1. intermediateCatchEvent dengan timerEventDefinition (tanpa label)
E2. textAnnotation "check again after an appropriate period of time so that the car owner doesnt constantly get notifications/fines"
E3. textAnnotation "> 30 days"
E4. serviceTask "send fine to car owner"
E5. serviceTask "check how much time passed since car service was due"
E6. exclusiveGateway (tanpa label)
E7. exclusiveGateway (tanpa label)
E8. serviceTask "send reminder to car owner"
E9. serviceTask "notify car owner"
E10. textAnnotation "car not at facility"
E11. textAnnotation "< 30 days"
E12. serviceTask "check if car is registered"
E13. serviceTask "check if car was transferred to service facility"
E14. manualTask "repair car"
E15. serviceTask "pay via app"
E16. exclusiveGateway (tanpa label)
E17. exclusiveGateway (tanpa label)
E18. exclusiveGateway (tanpa label)
E19. startEvent dengan timerEventDefinition (tanpa label)
E20. manualTask "enter car problems at service facility"
E21. manualTask "select payment method"
E22. manualTask "confirm receipt of payment"
E23. manualTask "confirm successful repair and grant "Pickerl""
E24. manualTask "enter time for next service"
E25. textAnnotation "car is not registered"
E26. parallelGateway (tanpa label)
E27. parallelGateway (tanpa label)
E28. exclusiveGateway (tanpa label)
E29. exclusiveGateway (tanpa label)
E30. endEvent (tanpa label)
E31. serviceTask "send status updates to car owner via e-mail"
E32. manualTask "use other payment method"
E33. textAnnotation "car is at facility"

Hubungan:
R1. sequenceFlow dari E12 ke E16
R2. sequenceFlow dari E16 ke E9
R3. sequenceFlow dari E9 ke E17
R4. sequenceFlow dari E21 ke E28
R5. sequenceFlow dari E28 ke E32
R6. sequenceFlow dari E28 ke E15
R7. sequenceFlow dari E32 ke E29
R8. sequenceFlow dari E15 ke E29
R9. sequenceFlow dari E29 ke E22
R10. sequenceFlow dari E22 ke E23
R11. sequenceFlow dari E13 ke E18
R12. sequenceFlow dari E23 ke E24
R13. sequenceFlow dari E20 ke E26
R14. sequenceFlow dari E26 ke E14
R15. sequenceFlow dari E26 ke E31
R16. sequenceFlow dari E31 ke E27
R17. sequenceFlow dari E14 ke E27
R18. sequenceFlow dari E24 ke E30
R19. sequenceFlow dari E27 ke E21
R20. sequenceFlow dari E17 ke E13
R21. sequenceFlow dari E4 ke E7
R22. sequenceFlow dari E8 ke E7
R23. sequenceFlow dari E5 ke E6
R24. sequenceFlow dari E6 ke E8
R25. sequenceFlow dari E6 ke E4
R26. sequenceFlow dari E7 ke E1
R27. sequenceFlow dari E18 ke E5
R28. sequenceFlow dari E18 ke E20
R29. sequenceFlow dari E19 ke E12
R30. sequenceFlow dari E1 ke E13
R31. sequenceFlow dari E16 ke E17
R32. association dari R24 ke E11
R33. association dari R25 ke E3
R34. association dari R27 ke E10
R35. association dari R28 ke E33
R36. association dari E2 ke E1
R37. association dari R31 ke E25
