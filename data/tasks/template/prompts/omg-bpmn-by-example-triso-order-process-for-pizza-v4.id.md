Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 23 elemen dan 24 hubungan.
Judul: triso - Order Process for Pizza V4

Elemen:
E1. participant "Pizza Customer"
E2. task "Select a pizza" (di dalam E1)
E3. task "Order a pizza" (di dalam E1)
E4. task "Pay the pizza" (di dalam E1)
E5. task "Eat the pizza" (di dalam E1)
E6. eventBasedGateway (tanpa label) (di dalam E1)
E7. intermediateCatchEvent dengan messageEventDefinition "pizza received" (di dalam E1)
E8. endEvent "Hunger satisfied" (di dalam E1)
E9. startEvent "Hungry for pizza" (di dalam E1)
E10. task "Ask for the pizza" (di dalam E1)
E11. intermediateCatchEvent dengan timerEventDefinition "60 minutes" (di dalam E1)
E12. participant "Pizza vendor"
E13. lane "clerk" (di dalam E12)
E14. task "Calm customer" (di dalam E13)
E15. parallelGateway (tanpa label) (di dalam E13)
E16. intermediateCatchEvent dengan messageEventDefinition "„where is my pizza?“" (di dalam E13)
E17. startEvent dengan messageEventDefinition "Order received" (di dalam E13)
E18. lane "pizza chef" (di dalam E12)
E19. task "Bake the pizza" (di dalam E18)
E20. lane "delivery boy" (di dalam E12)
E21. task "Deliver the pizza" (di dalam E20)
E22. task "Receive payment" (di dalam E20)
E23. endEvent dengan terminateEventDefinition (tanpa label) (di dalam E20)

Hubungan:
R1. sequenceFlow dari E17 ke E15
R2. sequenceFlow dari E19 ke E21
R3. sequenceFlow dari E21 ke E22
R4. sequenceFlow dari E22 ke E23
R5. sequenceFlow dari E15 ke E16
R6. sequenceFlow dari E15 ke E19
R7. sequenceFlow dari E14 ke E16
R8. sequenceFlow dari E16 ke E14
R9. sequenceFlow dari E9 ke E2
R10. sequenceFlow dari E2 ke E3
R11. sequenceFlow dari E3 ke E6
R12. sequenceFlow dari E6 ke E7
R13. sequenceFlow dari E6 ke E11
R14. sequenceFlow dari E11 ke E10
R15. sequenceFlow dari E7 ke E4
R16. sequenceFlow dari E10 ke E6
R17. sequenceFlow dari E4 ke E5
R18. sequenceFlow dari E5 ke E8
R19. messageFlow dari E3 ke E17 "pizza order"
R20. messageFlow dari E10 ke E16
R21. messageFlow dari E22 ke E4 "receipt"
R22. messageFlow dari E4 ke E22 "money"
R23. messageFlow dari E21 ke E7 "pizza"
R24. messageFlow dari E14 ke E10
