Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 23 elemen dan 26 hubungan.
Judul: V_g01

Elemen:
E1. serviceTask "The Robot makes the fries"
E2. serviceTask "The Robot asks fries or wedges."
E3. exclusiveGateway "fries?"
E4. exclusiveGateway (tanpa label)
E5. serviceTask "The Robot makes the wedges"
E6. parallelGateway (tanpa label)
E7. parallelGateway (tanpa label)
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
E19. exclusiveGateway (tanpa label)
E20. exclusiveGateway (tanpa label)
E21. exclusiveGateway "order finished?"
E22. startEvent "Start"
E23. endEvent "End"

Hubungan:
R1. sequenceFlow dari E22 ke E10
R2. sequenceFlow dari E10 ke E11
R3. sequenceFlow dari E11 ke E18
R4. sequenceFlow dari E2 ke E3
R5. sequenceFlow dari E3 ke E5 "no"
R6. sequenceFlow dari E1 ke E4
R7. sequenceFlow dari E5 ke E4
R8. sequenceFlow dari E4 ke E7
R9. sequenceFlow dari E9 ke E7
R10. sequenceFlow dari E7 ke E19
R11. sequenceFlow dari E18 ke E6
R12. sequenceFlow dari E6 ke E2
R13. sequenceFlow dari E3 ke E1
R14. sequenceFlow dari E15 ke E16
R15. sequenceFlow dari E16 ke E17
R16. sequenceFlow dari E17 ke E23
R17. sequenceFlow dari E13 ke E21
R18. sequenceFlow dari E14 ke E15
R19. sequenceFlow dari E21 ke E14
R20. sequenceFlow dari E19 ke E20
R21. sequenceFlow dari E20 ke E12
R22. sequenceFlow dari E21 ke E20
R23. sequenceFlow dari E12 ke E13
R24. sequenceFlow dari E18 ke E19
R25. sequenceFlow dari E6 ke E8
R26. sequenceFlow dari E8 ke E9
