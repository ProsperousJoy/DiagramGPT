Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 20 elemen dan 23 hubungan.
Judul: V_k09

Elemen:
E1. serviceTask "Read order"
E2. manualTask "Withdraw the Product from warehouse"
E3. serviceTask "Check if product is in stock"
E4. exclusiveGateway (tanpa label)
E5. exclusiveGateway "Is in stock?"
E6. startEvent "Storage management"
E7. manualTask "Check if the whole order is ready for shipment"
E8. exclusiveGateway "Order is ready for shipment?"
E9. serviceTask "Reorder from wholesaler"
E10. parallelGateway (tanpa label)
E11. manualTask "Register in stock management system"
E12. serviceTask "Waiting until arrives (handling system)"
E13. serviceTask "Demand delivery delay penalty from the wholesaler"
E14. exclusiveGateway (tanpa label)
E15. manualTask "Courier is requested"
E16. manualTask "Packing the products"
E17. exclusiveGateway "Arrived after more than ten days?"
E18. parallelGateway (tanpa label)
E19. manualTask "Shipping the order"
E20. endEvent "Order was shipped"

Hubungan:
R1. sequenceFlow dari E6 ke E1
R2. sequenceFlow dari E1 ke E4
R3. sequenceFlow dari E3 ke E5
R4. sequenceFlow dari E5 ke E2 "Yes"
R5. sequenceFlow dari E5 ke E9 "No"
R6. sequenceFlow dari E9 ke E12
R7. sequenceFlow dari E12 ke E17
R8. sequenceFlow dari E13 ke E14
R9. sequenceFlow dari E17 ke E13 "Yes"
R10. sequenceFlow dari E2 ke E7
R11. sequenceFlow dari E11 ke E7
R12. sequenceFlow dari E7 ke E8
R13. sequenceFlow dari E19 ke E20
R14. sequenceFlow dari E14 ke E11
R15. sequenceFlow dari E4 ke E3
R16. sequenceFlow dari E8 ke E4 "No"
R17. sequenceFlow dari E17 ke E14 "No"
R18. sequenceFlow dari E18 ke E19
R19. sequenceFlow dari E10 ke E16
R20. sequenceFlow dari E15 ke E18
R21. sequenceFlow dari E8 ke E10 "Yes"
R22. sequenceFlow dari E10 ke E15
R23. sequenceFlow dari E16 ke E18
