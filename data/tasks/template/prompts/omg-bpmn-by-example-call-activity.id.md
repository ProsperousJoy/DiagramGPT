Gambarlah diagram BPMN berikut dalam BPMN 2.0 XML. Diagram ini memiliki 15 elemen dan 14 hubungan.
Judul: Call Activity

Elemen:
E1. task "Order Handling"
E2. endEvent dengan terminateEventDefinition (tanpa label)
E3. userTask "Approve Customer"
E4. userTask "Approve Product"
E5. task "Quotation Handling"
E6. callActivity "Approve Order"
E7. userTask "Review Order"
E8. exclusiveGateway (tanpa label)
E9. parallelGateway (tanpa label)
E10. parallelGateway (tanpa label)
E11. endEvent (tanpa label)
E12. startEvent (tanpa label)
E13. endEvent (tanpa label)
E14. startEvent (tanpa label)
E15. task "Shipping Handling"

Hubungan:
R1. sequenceFlow dari E14 ke E5
R2. sequenceFlow dari E5 ke E6
R3. sequenceFlow dari E6 ke E8
R4. sequenceFlow dari E8 ke E9 "Approved"
R5. sequenceFlow dari E9 ke E1
R6. sequenceFlow dari E9 ke E15
R7. sequenceFlow dari E1 ke E10
R8. sequenceFlow dari E15 ke E10
R9. sequenceFlow dari E10 ke E7
R10. sequenceFlow dari E7 ke E13
R11. sequenceFlow dari E8 ke E2
R12. sequenceFlow dari E12 ke E3
R13. sequenceFlow dari E3 ke E4
R14. sequenceFlow dari E4 ke E11
