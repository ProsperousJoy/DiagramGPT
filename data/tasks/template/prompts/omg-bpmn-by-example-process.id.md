Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 11 elemen dan 11 hubungan.
Judul: Process

Elemen:
E1. task "Order Handling"
E2. endEvent dengan terminateEventDefinition (tanpa label)
E3. task "Quotation Handling"
E4. userTask "Approve Order"
E5. userTask "Review Order"
E6. exclusiveGateway (tanpa label)
E7. parallelGateway (tanpa label)
E8. parallelGateway (tanpa label)
E9. endEvent (tanpa label)
E10. startEvent (tanpa label)
E11. task "Shipping Handling"

Hubungan:
R1. sequenceFlow dari E10 ke E3
R2. sequenceFlow dari E3 ke E4
R3. sequenceFlow dari E4 ke E6
R4. sequenceFlow dari E6 ke E7 "Approved"
R5. sequenceFlow dari E7 ke E1
R6. sequenceFlow dari E7 ke E11
R7. sequenceFlow dari E1 ke E8
R8. sequenceFlow dari E11 ke E8
R9. sequenceFlow dari E8 ke E5
R10. sequenceFlow dari E5 ke E9
R11. sequenceFlow dari E6 ke E2
