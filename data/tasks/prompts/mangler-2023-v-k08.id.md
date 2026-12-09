Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 25 elemen dan 29 hubungan.
Judul: V_k08

Elemen:
E1. manualTask "customer logs into E-Shop"
E2. serviceTask "customer credentials being checked by system"
E3. manualTask "customer selects a product"
E4. manualTask "customer adds product to shopping cart"
E5. manualTask "customer saves product"
E6. manualTask "customer checks if product was already selected"
E7. serviceTask "Payment is prepared by system"
E8. exclusiveGateway "succesful login?"
E9. exclusiveGateway (tanpa label)
E10. exclusiveGateway "has customer selected all desired products?"
E11. parallelGateway (tanpa label)
E12. startEvent "Open E-Shop Homepage"
E13. manualTask "customer enters payment data"
E14. task "customer waits until bank confirms payment"
E15. parallelGateway (tanpa label)
E16. parallelGateway (tanpa label)
E17. serviceTask "Shipment is prepared by system"
E18. manualTask "customer enters shipping address"
E19. serviceTask "order is being finished by system"
E20. exclusiveGateway "if shipping adress == billing adress?"
E21. exclusiveGateway (tanpa label)
E22. parallelGateway (tanpa label)
E23. exclusiveGateway (tanpa label)
E24. endEvent "Close E-Shop Homepage"
E25. manualTask "customer enters an independent billing adress"

Hubungan:
R1. sequenceFlow dari E12 ke E1
R2. sequenceFlow dari E1 ke E2
R3. sequenceFlow dari E2 ke E8
R4. sequenceFlow dari E3 ke E4
R5. sequenceFlow dari E4 ke E5
R6. sequenceFlow dari E5 ke E6
R7. sequenceFlow dari E6 ke E10
R8. sequenceFlow dari E11 ke E7
R9. sequenceFlow dari E11 ke E17
R10. sequenceFlow dari E22 ke E19
R11. sequenceFlow dari E13 ke E16
R12. sequenceFlow dari E7 ke E15
R13. sequenceFlow dari E17 ke E15
R14. sequenceFlow dari E15 ke E13
R15. sequenceFlow dari E16 ke E18
R16. sequenceFlow dari E18 ke E20
R17. sequenceFlow dari E25 ke E21
R18. sequenceFlow dari E21 ke E22
R19. sequenceFlow dari E20 ke E21 "Yes"
R20. sequenceFlow dari E20 ke E25 "No"
R21. sequenceFlow dari E10 ke E11 "Yes"
R22. sequenceFlow dari E19 ke E23
R23. sequenceFlow dari E23 ke E24
R24. sequenceFlow dari E9 ke E3
R25. sequenceFlow dari E8 ke E9 "Yes"
R26. sequenceFlow dari E16 ke E14
R27. sequenceFlow dari E14 ke E22
R28. sequenceFlow dari E10 ke E9 "No"
R29. sequenceFlow dari E8 ke E23 "No"
