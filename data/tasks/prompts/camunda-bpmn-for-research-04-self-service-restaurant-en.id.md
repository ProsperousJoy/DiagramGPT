Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 34 elemen dan 39 hubungan.
Judul: 04-Self-service-restaurant-en

Elemen:
E1. participant "Guest food consumption"
E2. task "Enter restaurant" (di dalam E1)
E3. task "Choose dish" (di dalam E1)
E4. task "Place order" (di dalam E1)
E5. task "Pay money" (di dalam E1)
E6. task "Take buzzer" (di dalam E1)
E7. task "Get meal" (di dalam E1)
E8. task "Eat meal" (di dalam E1)
E9. startEvent dengan conditionalEventDefinition "Hunger noticed" (di dalam E1)
E10. intermediateCatchEvent dengan conditionalEventDefinition "wait for turn" (di dalam E1)
E11. intermediateCatchEvent dengan messageEventDefinition "Meal ready" (di dalam E1)
E12. endEvent "Not hungry anymore" (di dalam E1)
E13. participant "Employee order processing"
E14. task "Hand over meal" (di dalam E13)
E15. intermediateCatchEvent dengan messageEventDefinition "Guest appears" (di dalam E13)
E16. endEvent "Order processed" (di dalam E13)
E17. task "Enter order" (di dalam E13)
E18. task "Collect money" (di dalam E13)
E19. task "Set up buzzer" (di dalam E13)
E20. task "Hand over buzzer" (di dalam E13)
E21. task "Inform chef" (di dalam E13)
E22. task "Set off buzzer" (di dalam E13)
E23. eventBasedGateway (tanpa label) (di dalam E13)
E24. startEvent dengan messageEventDefinition "Order received" (di dalam E13)
E25. intermediateCatchEvent dengan messageEventDefinition "Meal ready" (di dalam E13)
E26. task "Call guest" (di dalam E13)
E27. intermediateCatchEvent dengan timerEventDefinition "5 minutes" (di dalam E13)
E28. textAnnotation "POS system" (di dalam E13)
E29. participant "Chef meal preparation"
E30. task "Prepare meal" (di dalam E29)
E31. task "Place meal in hatch" (di dalam E29)
E32. task "Inform employee" (di dalam E29)
E33. startEvent dengan messageEventDefinition "Meal needed" (di dalam E29)
E34. endEvent "Meal prepared" (di dalam E29)

Hubungan:
R1. messageFlow dari E4 ke E24
R2. messageFlow dari E18 ke E5
R3. messageFlow dari E5 ke E18
R4. messageFlow dari E20 ke E6
R5. messageFlow dari E22 ke E11
R6. messageFlow dari E7 ke E15
R7. messageFlow dari E14 ke E7
R8. messageFlow dari E21 ke E33
R9. messageFlow dari E32 ke E25
R10. messageFlow dari E26 ke E1
R11. sequenceFlow dari E9 ke E2
R12. sequenceFlow dari E2 ke E3
R13. sequenceFlow dari E3 ke E10
R14. sequenceFlow dari E10 ke E4
R15. sequenceFlow dari E4 ke E5
R16. sequenceFlow dari E5 ke E6
R17. sequenceFlow dari E6 ke E11
R18. sequenceFlow dari E11 ke E7
R19. sequenceFlow dari E7 ke E8
R20. sequenceFlow dari E8 ke E12
R21. sequenceFlow dari E24 ke E17
R22. sequenceFlow dari E17 ke E18
R23. sequenceFlow dari E18 ke E19
R24. sequenceFlow dari E19 ke E20
R25. sequenceFlow dari E20 ke E21
R26. sequenceFlow dari E21 ke E25
R27. sequenceFlow dari E25 ke E22
R28. sequenceFlow dari E22 ke E23
R29. sequenceFlow dari E23 ke E15
R30. sequenceFlow dari E15 ke E14
R31. sequenceFlow dari E14 ke E16
R32. sequenceFlow dari E23 ke E27
R33. sequenceFlow dari E27 ke E26
R34. sequenceFlow dari E26 ke E23
R35. association dari E17 ke E28
R36. sequenceFlow dari E33 ke E30
R37. sequenceFlow dari E30 ke E31
R38. sequenceFlow dari E31 ke E32
R39. sequenceFlow dari E32 ke E34
